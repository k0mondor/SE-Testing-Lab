package com.sconnect.server.controller;

import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.core.JsonParser;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
import com.sconnect.server.common.data.simulation.SimulationLoad;
import com.sconnect.server.common.data.simulation.SimulationRunStatus;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.simulation.SimulationClient;
import com.sconnect.server.service.simulation.SimulationHistoryService;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.io.IOException;
import java.net.ConnectException;
import java.net.URI;
import java.net.UnknownHostException;
import java.net.http.HttpConnectTimeoutException;
import java.net.http.HttpTimeoutException;
import java.nio.channels.UnresolvedAddressException;
import java.nio.charset.StandardCharsets;
import java.time.Clock;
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
    private static final String TWO_BUS_CASE_ID = SimulationHistoryService.TWO_BUS_CASE_ID;
    private static final String THREE_BUS_CASE_ID = SimulationHistoryService.THREE_BUS_CASE_ID;
    private static final int MAX_REQUEST_BYTES = 4096;
    private static final double DEFAULT_LOAD_FACTOR = 1.0;
    private static final double MIN_LOAD_FACTOR = 0.5;
    private static final double MAX_LOAD_FACTOR = 1.5;
    private static final double MIN_P_MW = 0.0;
    private static final double MAX_P_MW = 2.0;
    private static final double MIN_Q_MVAR = 0.0;
    private static final double MAX_Q_MVAR = 0.6;
    private static final Set<String> BUS_IDS_TWO = Set.of("BUS-SLACK", "BUS-LOAD");
    private static final Set<String> LINE_IDS_TWO = Set.of("LINE-1");
    private static final Set<String> BUS_IDS_THREE = Set.of("BUS-SLACK", "BUS-A", "BUS-B");
    private static final Set<String> LINE_IDS_THREE = Set.of("LINE-1", "LINE-2");
    private static final Set<String> LOAD_BUS_IDS = Set.of("BUS-A", "BUS-B");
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

    @JsonInclude(JsonInclude.Include.NON_NULL)
    public record RunResponse(UUID runId, String caseId, Double loadFactor, List<SimulationLoad> loads,
                              boolean converged, List<BusResult> buses, List<LineResult> lines) {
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

    private record ValidatedRequest(String caseId, Double loadFactor, boolean explicitLoadFactor,
                                    List<SimulationLoad> loads, String loadsJson) {
    }

    private record RequestValidation(ValidatedRequest request, ErrorSpec error) {
        static RequestValidation accepted(ValidatedRequest request) {
            return new RequestValidation(request, null);
        }

        static RequestValidation rejected(ErrorSpec error) {
            return new RequestValidation(null, error);
        }
    }

    private sealed interface Outcome permits SuccessOutcome, FailureOutcome {
    }

    private record SuccessOutcome(ResponseEntity<?> response, String resultJson) implements Outcome {
    }

    private record FailureOutcome(ResponseEntity<?> response, SimulationRunStatus status) implements Outcome {
    }

    private final SimulationClient client;
    private final ObjectMapper mapper;
    private final SimulationHistoryService historyService;
    private final Clock clock;

    @Autowired
    public SimulationController(ObjectMapper mapper, SimulationHistoryService historyService,
            @Value("${simulation.endpoint:http://simulation:8080/simulate}") URI endpoint,
            @Value("${simulation.connect-timeout-ms:2000}") int connectMs,
            @Value("${simulation.request-timeout-ms:5000}") int requestMs) {
        this(mapper, historyService, endpoint, connectMs, requestMs, Clock.systemUTC());
    }

    SimulationController(ObjectMapper mapper, SimulationHistoryService historyService,
            URI endpoint, int connectMs, int requestMs, Clock clock) {
        this.mapper = mapper;
        this.historyService = historyService;
        this.client = new SimulationClient(endpoint, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
        this.clock = clock;
    }

    @PostMapping("/run")
    @PreAuthorize("hasAuthority('SIMULATION_ENGINEER') and principal.id != null and principal.tenantId != null and !principal.tenantId.isNullUid()")
    public ResponseEntity<?> run(
            @RequestHeader(value = HttpHeaders.CONTENT_TYPE, required = false) String contentType,
            @RequestBody(required = false) byte[] input,
            @AuthenticationPrincipal SecurityUser user) {
        if (!isJson(contentType)) {
            return error(UNSUPPORTED_MEDIA_TYPE);
        }
        return handle(input, user.getTenantId(), user.getId());
    }

    ResponseEntity<?> handle(byte[] input, TenantId tenantId, UserId userId) {
        if (input == null || input.length == 0) {
            return error(INVALID_INPUT);
        }
        if (input.length > MAX_REQUEST_BYTES) {
            return error(PAYLOAD_TOO_LARGE);
        }

        JsonNode request = parseStrictJson(input);
        RequestValidation validation = validateRequest(request);
        if (validation.error() != null) {
            return error(validation.error());
        }
        ValidatedRequest validated = validation.request();

        ObjectNode internalRequest = mapper.createObjectNode().put("caseId", validated.caseId());
        if (validated.explicitLoadFactor()) {
            internalRequest.put("loadFactor", validated.loadFactor());
        } else if (validated.loads() != null) {
            internalRequest.set("loads", mapper.valueToTree(validated.loads()));
        }

        UUID runId = UUID.randomUUID();
        long createdAt = clock.millis();
        logAccepted(runId);
        long startedNanos = System.nanoTime();
        Outcome outcome;
        try {
            SimulationClient.Response response = client.run(internalRequest.toString());
            outcome = mapResponse(response, runId, validated);
        } catch (HttpTimeoutException e) {
            logDownstreamFailure(runId, failureType(e), startedNanos);
            outcome = failure(SIMULATION_TIMEOUT);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            logDownstreamFailure(runId, "INTERRUPTED", startedNanos);
            outcome = failure(SIMULATION_UNAVAILABLE);
        } catch (IOException e) {
            String type = failureType(e);
            logDownstreamFailure(runId, type, startedNanos);
            outcome = failure("CONNECT_TIMEOUT".equals(type) ? SIMULATION_TIMEOUT : SIMULATION_UNAVAILABLE);
        } catch (RuntimeException e) {
            logDownstreamFailure(runId, "RESPONSE_PROCESSING_ERROR", startedNanos);
            outcome = failure(SIMULATION_BAD_RESPONSE);
        }
        return finish(outcome, runId, createdAt, validated, tenantId, userId);
    }

    private RequestValidation validateRequest(JsonNode request) {
        if (request == null || !request.isObject() || !request.has("caseId") || !request.get("caseId").isTextual()) {
            return RequestValidation.rejected(INVALID_INPUT);
        }
        String caseId = request.get("caseId").textValue();
        if (caseId.isBlank()) {
            return RequestValidation.rejected(INVALID_INPUT);
        }

        if (TWO_BUS_CASE_ID.equals(caseId)) {
            if (!((request.size() == 1 && request.has("caseId"))
                    || (request.size() == 2 && request.has("caseId") && request.has("loadFactor")))) {
                return RequestValidation.rejected(INVALID_INPUT);
            }
            double factor = DEFAULT_LOAD_FACTOR;
            boolean explicit = request.has("loadFactor");
            if (explicit) {
                Double parsed = finiteNumber(request.get("loadFactor"));
                if (parsed == null || parsed < MIN_LOAD_FACTOR || parsed > MAX_LOAD_FACTOR) {
                    return RequestValidation.rejected(INVALID_INPUT);
                }
                factor = parsed;
            }
            return RequestValidation.accepted(
                    new ValidatedRequest(TWO_BUS_CASE_ID, factor, explicit, null, null));
        }

        if (THREE_BUS_CASE_ID.equals(caseId)) {
            if (request.size() != 2 || !request.has("loads")) {
                return RequestValidation.rejected(INVALID_INPUT);
            }
            List<SimulationLoad> loads = loads(request.get("loads"));
            if (loads == null) {
                return RequestValidation.rejected(INVALID_INPUT);
            }
            return RequestValidation.accepted(new ValidatedRequest(
                    THREE_BUS_CASE_ID, null, false, loads, mapper.valueToTree(loads).toString()));
        }

        // Preserve G0 v2's 404 for an ordinary unknown case. A payload carrying multi-case fields is a
        // malformed draft request and is rejected before dispatch as required by the Sprint 3 draft.
        if (request.has("loads") || !(request.size() == 1 || (request.size() == 2 && request.has("loadFactor")))) {
            return RequestValidation.rejected(INVALID_INPUT);
        }
        return RequestValidation.rejected(UNKNOWN_CASE);
    }

    private List<SimulationLoad> loads(JsonNode records) {
        if (records == null || !records.isArray() || records.size() != LOAD_BUS_IDS.size()) {
            return null;
        }
        List<SimulationLoad> loads = new ArrayList<>(records.size());
        Set<String> ids = new HashSet<>();
        for (JsonNode record : records) {
            if (!hasExactFields(record, "busId", "pMw", "qMvar") || !record.get("busId").isTextual()) {
                return null;
            }
            String busId = record.get("busId").textValue();
            Double pMw = finiteNumber(record.get("pMw"));
            Double qMvar = finiteNumber(record.get("qMvar"));
            if (!LOAD_BUS_IDS.contains(busId) || !ids.add(busId) || pMw == null || qMvar == null
                    || pMw < MIN_P_MW || pMw > MAX_P_MW || qMvar < MIN_Q_MVAR || qMvar > MAX_Q_MVAR) {
                return null;
            }
            loads.add(new SimulationLoad(busId, pMw, qMvar));
        }
        return ids.equals(LOAD_BUS_IDS) ? loads : null;
    }

    private Outcome mapResponse(SimulationClient.Response response, UUID runId, ValidatedRequest request) {
        int status = response.statusCode();
        if (status == 200) {
            return success(response.body(), runId, request);
        }
        if (status == 503) {
            return failure(SIMULATION_UNAVAILABLE);
        }
        if (status == 500) {
            return failure(SIMULATION_BAD_RESPONSE);
        }

        String code = controlledDownstreamCode(response.body());
        if (status == 400 && "INVALID_INPUT".equals(code)) {
            return failure(INVALID_INPUT);
        }
        if (status == 404 && "UNKNOWN_CASE".equals(code)) {
            return failure(UNKNOWN_CASE);
        }
        if (status == 413 && "PAYLOAD_TOO_LARGE".equals(code)) {
            return failure(PAYLOAD_TOO_LARGE);
        }
        if (status == 415 && "UNSUPPORTED_MEDIA_TYPE".equals(code)) {
            return failure(UNSUPPORTED_MEDIA_TYPE);
        }
        if (status == 422 && "NOT_CONVERGED".equals(code)) {
            return failure(NOT_CONVERGED);
        }
        return failure(SIMULATION_BAD_RESPONSE);
    }

    private Outcome success(String body, UUID runId, ValidatedRequest request) {
        JsonNode result = parseStrictJson(body.getBytes(StandardCharsets.UTF_8));
        if (!hasExactFields(result, "caseId", "converged", "buses", "lines")
                || !request.caseId().equals(result.path("caseId").textValue())
                || !result.path("converged").isBoolean()
                || !result.path("converged").booleanValue()) {
            return failure(SIMULATION_BAD_RESPONSE);
        }
        boolean threeBus = THREE_BUS_CASE_ID.equals(request.caseId());
        List<BusResult> buses = buses(result.get("buses"), threeBus ? BUS_IDS_THREE : BUS_IDS_TWO);
        List<LineResult> lines = lines(result.get("lines"), threeBus ? LINE_IDS_THREE : LINE_IDS_TWO);
        if (buses == null || lines == null) {
            return failure(SIMULATION_BAD_RESPONSE);
        }
        RunResponse response = new RunResponse(runId, request.caseId(), request.loadFactor(), request.loads(),
                true, buses, lines);
        return new SuccessOutcome(ResponseEntity.ok(response), mapper.valueToTree(response).toString());
    }

    private FailureOutcome failure(ErrorSpec error) {
        return new FailureOutcome(error(error), SimulationRunStatus.valueOf(error.code()));
    }

    private ResponseEntity<?> finish(Outcome outcome, UUID runId, long createdAt, ValidatedRequest request,
                                     TenantId tenantId, UserId userId) {
        if (outcome instanceof SuccessOutcome success) {
            historyService.save(new SimulationHistoryRecord(runId, tenantId.getId(), userId.getId(), request.caseId(),
                    request.loadFactor(), request.loadsJson(), createdAt, SimulationRunStatus.SUCCESS,
                    success.resultJson(), null));
            logCompleted(runId, success.response());
            return success.response();
        }
        FailureOutcome failure = (FailureOutcome) outcome;
        historyService.save(new SimulationHistoryRecord(runId, tenantId.getId(), userId.getId(), request.caseId(),
                request.loadFactor(), request.loadsJson(), createdAt, failure.status(), null,
                failure.status().name()));
        logCompleted(runId, failure.response());
        return failure.response();
    }

    private List<BusResult> buses(JsonNode records, Set<String> expectedIds) {
        if (records == null || !records.isArray() || records.size() != expectedIds.size()) {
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
            if (!expectedIds.contains(id) || !ids.add(id) || value == null) {
                return null;
            }
            buses.add(new BusResult(id, value));
        }
        return ids.equals(expectedIds) ? buses : null;
    }

    private List<LineResult> lines(JsonNode records, Set<String> expectedIds) {
        if (records == null || !records.isArray() || records.size() != expectedIds.size()) {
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
            if (!expectedIds.contains(id) || !ids.add(id) || value == null) {
                return null;
            }
            lines.add(new LineResult(id, value));
        }
        return ids.equals(expectedIds) ? lines : null;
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

    private void logDownstreamFailure(UUID runId, String failureType, long startedNanos) {
        log.warn("Simulation run downstream failure: runId={}, failureType={}, elapsedMs={}", runId, failureType,
                Duration.ofNanos(System.nanoTime() - startedNanos).toMillis());
    }

    static String failureType(Throwable failure) {
        if (failure instanceof HttpConnectTimeoutException) {
            return "CONNECT_TIMEOUT";
        }
        if (failure instanceof HttpTimeoutException) {
            return "REQUEST_TIMEOUT";
        }
        for (Throwable current = failure; current != null; current = current.getCause()) {
            if (current instanceof UnknownHostException || current instanceof UnresolvedAddressException) {
                return "DNS_RESOLUTION_FAILED";
            }
            if (current instanceof java.net.NoRouteToHostException) {
                return "NO_ROUTE_TO_HOST";
            }
            if (current instanceof ConnectException) {
                String message = current.getMessage();
                if (message != null) {
                    String normalized = message.toLowerCase(java.util.Locale.ROOT);
                    if (normalized.contains("timed out") || normalized.contains("timeout")) {
                        return "CONNECT_TIMEOUT";
                    }
                    if (!normalized.contains("refused")) {
                        return "CONNECTION_FAILED";
                    }
                }
                return "CONNECTION_REFUSED";
            }
            if (current.getCause() == current) {
                break;
            }
        }
        return "IO_FAILURE";
    }
}
