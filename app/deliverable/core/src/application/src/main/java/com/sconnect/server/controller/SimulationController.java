package com.sconnect.server.controller;

import com.fasterxml.jackson.core.JsonParser;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sconnect.server.service.simulation.SimulationClient;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpTimeoutException;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.UUID;

@RestController
@RequestMapping("/api/simulation")
public class SimulationController {
    private static final Logger log = LoggerFactory.getLogger(SimulationController.class);
    private static final String CASE_ID = "two-bus-20kv-v1";
    private static final String INTERNAL_REQUEST = "{\"caseId\":\"" + CASE_ID + "\"}";
    private static final int MAX_REQUEST_BYTES = 4096;
    private static final Set<String> BUS_IDS = Set.of("BUS-SLACK", "BUS-LOAD");
    private static final Set<String> LINE_IDS = Set.of("LINE-1");
    private static final Set<String> DOWNSTREAM_CODES = Set.of(
            "INVALID_INPUT", "UNKNOWN_CASE", "PAYLOAD_TOO_LARGE", "UNSUPPORTED_MEDIA_TYPE",
            "NOT_CONVERGED", "INTERNAL_ERROR");

    private static final ErrorSpec INVALID_INPUT = new ErrorSpec(400, "INVALID_INPUT", "输入参数错误");
    private static final ErrorSpec UNKNOWN_CASE = new ErrorSpec(404, "UNKNOWN_CASE", "算例不存在");
    private static final ErrorSpec PAYLOAD_TOO_LARGE = new ErrorSpec(413, "PAYLOAD_TOO_LARGE", "请求体过大");
    private static final ErrorSpec UNSUPPORTED_MEDIA_TYPE =
            new ErrorSpec(415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误");
    private static final ErrorSpec NOT_CONVERGED = new ErrorSpec(422, "NOT_CONVERGED", "仿真未收敛");
    private static final ErrorSpec SIMULATION_BAD_RESPONSE =
            new ErrorSpec(502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
    private static final ErrorSpec SIMULATION_UNAVAILABLE =
            new ErrorSpec(503, "SIMULATION_UNAVAILABLE", "仿真服务不可用");
    private static final ErrorSpec SIMULATION_TIMEOUT =
            new ErrorSpec(504, "SIMULATION_TIMEOUT", "请求超时");

    public record RunResponse(UUID runId, String caseId, boolean converged,
                              List<BusResult> buses, List<LineResult> lines) {
    }

    public record BusResult(String id, double voltagePu) {
    }

    public record LineResult(String id, double loadingPercent) {
    }

    public record ErrorResponse(ErrorDetail error) {
    }

    public record ErrorDetail(String code, String message) {
    }

    private record ErrorSpec(int status, String code, String message) {
    }

    private final SimulationClient client;
    private final ObjectMapper mapper;

    public SimulationController(ObjectMapper mapper,
            @Value("${simulation.endpoint:http://simulation:8080/simulate}") URI endpoint,
            @Value("${simulation.connect-timeout-ms:2000}") int connectMs,
            @Value("${simulation.request-timeout-ms:5000}") int requestMs) {
        this.mapper = mapper;
        this.client = new SimulationClient(endpoint, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
    }

    @PostMapping("/run")
    @PreAuthorize("hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()")
    public ResponseEntity<?> run(
            @RequestHeader(value = HttpHeaders.CONTENT_TYPE, required = false) String contentType,
            @RequestBody(required = false) byte[] input) {
        if (!isJson(contentType)) {
            return error(UNSUPPORTED_MEDIA_TYPE);
        }
        return handle(input);
    }

    ResponseEntity<?> handle(byte[] input) {
        if (input == null || input.length == 0) {
            return error(INVALID_INPUT);
        }
        if (input.length > MAX_REQUEST_BYTES) {
            return error(PAYLOAD_TOO_LARGE);
        }

        JsonNode request = parseStrictJson(input);
        if (request == null || !request.isObject() || request.size() != 1 || !request.has("caseId")) {
            return error(INVALID_INPUT);
        }
        JsonNode caseNode = request.get("caseId");
        if (!caseNode.isTextual() || caseNode.textValue().isBlank()) {
            return error(INVALID_INPUT);
        }
        if (!CASE_ID.equals(caseNode.textValue())) {
            return error(UNKNOWN_CASE);
        }

        UUID runId = UUID.randomUUID();
        logAccepted(runId);
        try {
            SimulationClient.Response response = client.run(INTERNAL_REQUEST);
            ResponseEntity<?> result = mapResponse(response, runId);
            logCompleted(runId, result);
            return result;
        } catch (HttpTimeoutException e) {
            return error(SIMULATION_TIMEOUT);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            return error(SIMULATION_UNAVAILABLE);
        } catch (IOException e) {
            return error(SIMULATION_UNAVAILABLE);
        } catch (RuntimeException e) {
            return error(SIMULATION_BAD_RESPONSE);
        }
    }

    private ResponseEntity<?> mapResponse(SimulationClient.Response response, UUID runId) {
        int status = response.statusCode();
        if (status == 200) {
            return success(response.body(), runId);
        }
        if (status == 503) {
            return error(SIMULATION_UNAVAILABLE);
        }
        if (status == 500) {
            return error(SIMULATION_BAD_RESPONSE);
        }

        String code = controlledDownstreamCode(response.body());
        if (status == 400 && "INVALID_INPUT".equals(code)) {
            return error(INVALID_INPUT);
        }
        if (status == 404 && "UNKNOWN_CASE".equals(code)) {
            return error(UNKNOWN_CASE);
        }
        if (status == 413 && "PAYLOAD_TOO_LARGE".equals(code)) {
            return error(PAYLOAD_TOO_LARGE);
        }
        if (status == 415 && "UNSUPPORTED_MEDIA_TYPE".equals(code)) {
            return error(UNSUPPORTED_MEDIA_TYPE);
        }
        if (status == 422 && "NOT_CONVERGED".equals(code)) {
            return error(NOT_CONVERGED);
        }
        return error(SIMULATION_BAD_RESPONSE);
    }

    private ResponseEntity<?> success(String body, UUID runId) {
        JsonNode result = parseStrictJson(body.getBytes(StandardCharsets.UTF_8));
        if (!hasExactFields(result, "caseId", "converged", "buses", "lines")
                || !CASE_ID.equals(result.path("caseId").textValue())
                || !result.path("converged").isBoolean()
                || !result.path("converged").booleanValue()) {
            return error(SIMULATION_BAD_RESPONSE);
        }
        List<BusResult> buses = buses(result.get("buses"));
        List<LineResult> lines = lines(result.get("lines"));
        if (buses == null || lines == null) {
            return error(SIMULATION_BAD_RESPONSE);
        }
        return ResponseEntity.ok(new RunResponse(runId, CASE_ID, true, buses, lines));
    }

    private List<BusResult> buses(JsonNode records) {
        if (!records.isArray() || records.size() != BUS_IDS.size()) {
            return null;
        }
        List<BusResult> buses = new ArrayList<>(records.size());
        Set<String> ids = new HashSet<>();
        for (JsonNode record : records) {
            if (!hasExactFields(record, "id", "voltagePu") || !record.get("id").isTextual()) {
                return null;
            }
            String id = record.get("id").textValue();
            Double value = finiteNumber(record.get("voltagePu"));
            if (!BUS_IDS.contains(id) || !ids.add(id) || value == null) {
                return null;
            }
            buses.add(new BusResult(id, value));
        }
        return ids.equals(BUS_IDS) ? buses : null;
    }

    private List<LineResult> lines(JsonNode records) {
        if (!records.isArray() || records.size() != LINE_IDS.size()) {
            return null;
        }
        List<LineResult> lines = new ArrayList<>(records.size());
        Set<String> ids = new HashSet<>();
        for (JsonNode record : records) {
            if (!hasExactFields(record, "id", "loadingPercent") || !record.get("id").isTextual()) {
                return null;
            }
            String id = record.get("id").textValue();
            Double value = finiteNumber(record.get("loadingPercent"));
            if (!LINE_IDS.contains(id) || !ids.add(id) || value == null) {
                return null;
            }
            lines.add(new LineResult(id, value));
        }
        return ids.equals(LINE_IDS) ? lines : null;
    }

    private boolean hasExactFields(JsonNode node, String... expected) {
        if (node == null || !node.isObject() || node.size() != expected.length) {
            return false;
        }
        for (String field : expected) {
            if (!node.has(field)) {
                return false;
            }
        }
        return true;
    }

    private boolean isJson(String contentType) {
        if (contentType == null || contentType.isBlank()) {
            return false;
        }
        try {
            return MediaType.parseMediaType(contentType).equalsTypeAndSubtype(MediaType.APPLICATION_JSON);
        } catch (IllegalArgumentException e) {
            return false;
        }
    }

    private Double finiteNumber(JsonNode node) {
        if (node == null || !node.isNumber()) {
            return null;
        }
        double value = node.doubleValue();
        return Double.isFinite(value) ? value : null;
    }

    private String controlledDownstreamCode(String body) {
        if (body.length() > MAX_REQUEST_BYTES) {
            return null;
        }
        JsonNode root = parseStrictJson(body.getBytes(StandardCharsets.UTF_8));
        JsonNode code = root == null ? null : root.path("error").path("code");
        if (code == null || !code.isTextual() || !DOWNSTREAM_CODES.contains(code.textValue())) {
            return null;
        }
        return code.textValue();
    }

    private JsonNode parseStrictJson(byte[] input) {
        try (JsonParser parser = mapper.getFactory().createParser(input)) {
            parser.enable(JsonParser.Feature.STRICT_DUPLICATE_DETECTION);
            JsonNode node = mapper.readTree(parser);
            return node != null && parser.nextToken() == null ? node : null;
        } catch (IOException | RuntimeException e) {
            return null;
        }
    }

    private ResponseEntity<ErrorResponse> error(ErrorSpec error) {
        return ResponseEntity.status(error.status()).body(
                new ErrorResponse(new ErrorDetail(error.code(), error.message())));
    }

    private void logAccepted(UUID runId) {
        log.info("Simulation run accepted: runId={}", runId);
    }

    private void logCompleted(UUID runId, ResponseEntity<?> response) {
        String code = response.getBody() instanceof ErrorResponse error ? error.error().code() : "OK";
        log.info("Simulation run completed: runId={}, status={}, code={}",
                runId, response.getStatusCode().value(), code);
    }
}
