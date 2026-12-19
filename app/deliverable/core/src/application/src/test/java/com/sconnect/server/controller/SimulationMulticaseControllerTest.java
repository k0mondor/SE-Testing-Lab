package com.sconnect.server.controller;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sun.net.httpserver.HttpServer;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
import com.sconnect.server.common.data.simulation.SimulationRunStatus;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.simulation.InMemorySimulationHistoryDao;
import com.sconnect.server.service.simulation.SimulationHistoryService;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;

import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.time.Clock;
import java.time.Instant;
import java.time.ZoneOffset;
import java.util.List;
import java.util.UUID;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class SimulationMulticaseControllerTest {
    private static final String TWO = "two-bus-20kv-v1";
    private static final String THREE = "three-bus-20kv-v1";
    private static final TenantId TENANT = TenantId.fromUUID(UUID.randomUUID());
    private static final UserId USER = new UserId(UUID.randomUUID());
    private static final long CREATED_AT = Instant.parse("2026-12-19T03:00:00Z").toEpochMilli();
    private static final Clock CLOCK = Clock.fixed(Instant.ofEpochMilli(CREATED_AT), ZoneOffset.UTC);
    private static final String DEFAULT_THREE = """
            {"caseId":"three-bus-20kv-v1","loads":[
              {"busId":"BUS-A","pMw":1,"qMvar":0.3},
              {"busId":"BUS-B","pMw":1,"qMvar":0.3}
            ]}
            """;
    private static final String VALID_THREE_RESULT = """
            {"caseId":"three-bus-20kv-v1","converged":true,
             "buses":[
               {"id":"BUS-B","voltagePu":0.997},
               {"id":"BUS-SLACK","voltagePu":1.0},
               {"id":"BUS-A","voltagePu":0.998}
             ],
             "lines":[
               {"id":"LINE-2","loadingPercent":20.0},
               {"id":"LINE-1","loadingPercent":40.0}
             ]}
            """;

    private final ObjectMapper mapper = new ObjectMapper();
    private final InMemorySimulationHistoryDao dao = new InMemorySimulationHistoryDao();
    private final SimulationHistoryService history = new SimulationHistoryService(dao);
    private final AtomicReference<String> sentBody = new AtomicReference<>();
    private HttpServer downstream;
    private SimulationController controller;
    private SimulationHistoryController historyController;
    private SecurityUser engineer;
    private volatile int calls;
    private volatile int status;
    private volatile String downstreamBody;

    @BeforeEach
    void setUp() throws Exception {
        downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        downstream.createContext("/run", exchange -> {
            try (exchange) {
                calls++;
                sentBody.set(new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8));
                byte[] bytes = downstreamBody.getBytes(StandardCharsets.UTF_8);
                exchange.sendResponseHeaders(status, bytes.length);
                exchange.getResponseBody().write(bytes);
            }
        });
        downstream.start();
        status = 200;
        downstreamBody = VALID_THREE_RESULT;
        calls = 0;
        dao.clear();
        engineer = new SecurityUser(USER);
        engineer.setTenantId(TENANT);
        engineer.setAuthority(Authority.SIMULATION_ENGINEER);
        engineer.setEmail("engineer@example.invalid");
        URI endpoint = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
        controller = new SimulationController(mapper, history, endpoint, 1000, 2000, CLOCK);
        historyController = new SimulationHistoryController(history, mapper);
    }

    @AfterEach
    void tearDown() {
        downstream.stop(0);
    }

    private ResponseEntity<?> run(String json) {
        return controller.handle(json.getBytes(StandardCharsets.UTF_8), TENANT, USER);
    }

    private JsonNode body(ResponseEntity<?> response) {
        return mapper.valueToTree(response.getBody());
    }

    private void assertInvalid(String label, String json) {
        var response = run(json);
        assertEquals(400, response.getStatusCode().value(), label + ": " + json);
        JsonNode error = body(response);
        assertEquals("INVALID_INPUT", error.at("/error/code").asText(), label);
        assertEquals("输入参数错误", error.at("/error/message").asText(), label);
    }

    private static void assertLoads(JsonNode expected, JsonNode actual, String message) {
        assertNotNull(actual, message);
        assertEquals(expected.size(), actual.size(), message);
        for (int i = 0; i < expected.size(); i++) {
            assertEquals(expected.get(i).get("busId").asText(), actual.get(i).get("busId").asText(), message);
            assertEquals(expected.get(i).get("pMw").asDouble(), actual.get(i).get("pMw").asDouble(), 0.0, message);
            assertEquals(expected.get(i).get("qMvar").asDouble(), actual.get(i).get("qMvar").asDouble(), 0.0, message);
        }
    }

    @Test
    void threeBusLoadsAreValidatedForwardedAndReturnedWithoutLoadFactor() throws Exception {
        var response = run(DEFAULT_THREE);

        assertEquals(200, response.getStatusCode().value(), String.valueOf(body(response)));
        JsonNode publicBody = body(response);
        assertEquals(0, publicBody.size() - List.of("runId", "caseId", "loads", "converged", "buses", "lines").stream()
                .filter(publicBody::has).count());
        assertEquals(THREE, publicBody.get("caseId").asText());
        assertFalse(publicBody.has("loadFactor"));
        assertTrue(publicBody.get("converged").booleanValue());
        assertEquals(3, publicBody.get("buses").size());
        assertEquals(2, publicBody.get("lines").size());
        assertEquals("BUS-A", publicBody.at("/loads/0/busId").asText());
        assertEquals(1.0, publicBody.at("/loads/0/pMw").asDouble());
        assertEquals(0.3, publicBody.at("/loads/0/qMvar").asDouble());
        assertEquals("BUS-B", publicBody.at("/loads/1/busId").asText());

        JsonNode internal = mapper.readTree(sentBody.get());
        assertEquals(2, internal.size());
        assertEquals(THREE, internal.get("caseId").asText());
        assertFalse(internal.has("loadFactor"));
        assertEquals(2, internal.get("loads").size());
        for (String forbidden : List.of("runId", "tenantId", "userId", "token", "endpoint")) {
            assertFalse(internal.has(forbidden));
        }

        assertEquals(1, calls);
        assertEquals(1, dao.all().size());
        SimulationHistoryRecord saved = dao.all().get(0);
        assertEquals(THREE, saved.caseId());
        assertNull(saved.loadFactor());
        assertEquals(SimulationRunStatus.SUCCESS, saved.status());
        String runId = publicBody.get("runId").asText();
        var detail = mapper.valueToTree(historyController.detail(runId, engineer).getBody());
        assertEquals(0, detail.size() - List.of("runId", "caseId", "loads", "createdAt", "status", "result").stream()
                .filter(detail::has).count());
        assertEquals(THREE, detail.get("caseId").asText());
        assertEquals("SUCCESS", detail.get("status").asText());
        assertFalse(detail.has("loadFactor"));
        assertLoads(publicBody.get("loads"), detail.get("loads"), "detail loads");
        assertEquals(publicBody, detail.get("result"), "stored result equals public run response");

        JsonNode list = mapper.valueToTree(historyController.list(0, 20, engineer).getBody());
        assertEquals(1, list.get("totalElements").asLong());
        JsonNode item = list.at("/data/0");
        assertEquals(THREE, item.get("caseId").asText());
        assertEquals("SUCCESS", item.get("status").asText());
        assertFalse(item.has("loadFactor"));
        assertFalse(item.has("result"));
        assertLoads(publicBody.get("loads"), item.get("loads"), "list loads");
    }

    @Test
    void reversedOrderAndClosedRangeBoundariesAreAcceptedAndSnapshotKeepsValues() throws Exception {
        for (String loads : new String[]{
                "[{\"busId\":\"BUS-B\",\"pMw\":2,\"qMvar\":0.6},{\"busId\":\"BUS-A\",\"pMw\":0,\"qMvar\":0}]",
                "[{\"busId\":\"BUS-A\",\"pMw\":0.0,\"qMvar\":0.0},{\"busId\":\"BUS-B\",\"pMw\":2.0,\"qMvar\":0.6}]",
                "[{\"busId\":\"BUS-B\",\"pMw\":1.25,\"qMvar\":0.000001},{\"busId\":\"BUS-A\",\"pMw\":1.5,\"qMvar\":0.3}]"
        }) {
            String request = "{\"caseId\":\"" + THREE + "\",\"loads\":" + loads + "}";
            var response = run(request);
            assertEquals(200, response.getStatusCode().value(), request);
            JsonNode expected = mapper.readTree(loads);
            assertLoads(expected, body(response).get("loads"), "public snapshot must preserve submitted order and values");
            assertLoads(expected, mapper.readTree(sentBody.get()).get("loads"), "internal normalized loads");
        }
        assertEquals(3, calls);
    }

    @Test
    void malformedOrMixedModelInputsAreRejectedBeforeDispatchOrHistory() {
        String loadsA = "{\"busId\":\"BUS-A\",\"pMw\":1,\"qMvar\":0.3}";
        String loadsB = "{\"busId\":\"BUS-B\",\"pMw\":1,\"qMvar\":0.3}";
        String validLoads = "[" + loadsA + "," + loadsB + "]";
        String[] invalid = {
                "{\"caseId\":\"" + THREE + "\"}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":null}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":{}}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[" + loadsA + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[" + loadsA + "," + loadsB + "," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[" + loadsA + "," + loadsA + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[" + loadsA + ",{\"busId\":\"BUS-C\",\"pMw\":1,\"qMvar\":0.3}]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[" + loadsA + ",{\"busId\":\"bus-b\",\"pMw\":1,\"qMvar\":0.3}]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":1},{\"busId\":\"BUS-B\",\"pMw\":1,\"qMvar\":0.3}]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":1,\"qMvar\":0.3,\"extra\":0},{\"busId\":\"BUS-B\",\"pMw\":1,\"qMvar\":0.3}]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":true,\"pMw\":1,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":true,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":\"1\",\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":null,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":-0.00001,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":2.00001,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":1,\"qMvar\":-0.00001}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":1,\"qMvar\":0.60001}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":NaN,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":Infinity,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":[{\"busId\":\"BUS-A\",\"pMw\":1e400,\"qMvar\":0.3}," + loadsB + "]}",
                "{\"caseId\":\"" + THREE + "\",\"loadFactor\":1.0,\"loads\":" + validLoads + "}",
                "{\"caseId\":\"" + THREE + "\",\"loadFactor\":1.0}",
                "{\"caseId\":\"" + TWO + "\",\"loads\":" + validLoads + "}",
                "{\"caseId\":\"" + TWO + "\",\"loadFactor\":1.0,\"loads\":" + validLoads + "}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":" + validLoads + ",\"tenantId\":\"forged\"}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":" + validLoads + ",\"userId\":\"forged\"}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":" + validLoads + ",\"runId\":\"forged\"}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":" + validLoads + ",\"endpoint\":\"http://x\"}",
                "{\"caseId\":\"" + THREE + "\",\"loads\":" + validLoads + ",\"loads\":" + validLoads + "}",
                "{\"caseId\":\"unknown-model\",\"loads\":" + validLoads + "}",
                "{\"caseId\":null,\"loads\":" + validLoads + "}",
                "{\"caseId\":\"three-bus-20kv-v1\",\"loads\":" + validLoads + "} trailing",
                DEFAULT_THREE + " {}",
        };
        for (int i = 0; i < invalid.length; i++) {
            assertInvalid("invalid[" + i + "]", invalid[i]);
        }
        assertEquals(0, calls);
        assertTrue(dao.all().isEmpty());
    }

    @Test
    void acceptedThreeBusFailureRetainsTheSubmittedLoadsSnapshot() throws Exception {
        status = 422;
        downstreamBody = "{\"error\":{\"code\":\"NOT_CONVERGED\",\"message\":\"internal secret\"}}";
        var response = run(DEFAULT_THREE);
        assertEquals(422, response.getStatusCode().value());
        assertEquals("NOT_CONVERGED", body(response).at("/error/code").asText());
        assertFalse(body(response).has("buses"));
        assertEquals(1, dao.all().size());
        SimulationHistoryRecord saved = dao.all().get(0);
        assertEquals(THREE, saved.caseId());
        assertNull(saved.loadFactor());
        assertEquals(SimulationRunStatus.NOT_CONVERGED, saved.status());
        assertEquals("NOT_CONVERGED", saved.errorCode());
        assertNull(saved.resultJson());

        var detail = historyController.detail(saved.runId().toString(), engineer);
        assertEquals(200, detail.getStatusCode().value());
        JsonNode body = mapper.valueToTree(detail.getBody());
        assertEquals(THREE, body.get("caseId").asText());
        assertFalse(body.has("loadFactor"));
        assertLoads(mapper.readTree(DEFAULT_THREE).get("loads"), body.get("loads"), "stored failure snapshot");
        assertEquals("NOT_CONVERGED", body.get("errorCode").asText());
        assertFalse(body.has("result"));

        JsonNode list = mapper.valueToTree(historyController.list(0, 20, engineer).getBody());
        assertEquals("NOT_CONVERGED", list.at("/data/0/status").asText());
        assertEquals("NOT_CONVERGED", list.at("/data/0/errorCode").asText());
        assertFalse(list.at("/data/0").has("loadFactor"));
        assertLoads(mapper.readTree(DEFAULT_THREE).get("loads"), list.at("/data/0/loads"), "failed list snapshot");
    }

    @Test
    void threeBusRejectsEveryInvalidDownstreamResultShape() throws Exception {
        List<String> invalid = List.of(
                VALID_THREE_RESULT.replace(THREE, "other-model"),
                VALID_THREE_RESULT.replace("\"converged\":true", "\"converged\":false"),
                VALID_THREE_RESULT.replace("\"lines\":", "\"loads\":[],\"lines\":"),
                VALID_THREE_RESULT.replace("\"BUS-A\"", "\"BUS-X\""),
                VALID_THREE_RESULT.replace("{\"id\":\"BUS-B\",\"voltagePu\":0.997},", ""),
                VALID_THREE_RESULT.replace("\"LINE-2\"", "\"LINE-1\""),
                VALID_THREE_RESULT.replace("0.997", "1e400"),
                VALID_THREE_RESULT.replace("20.0", "true"),
                VALID_THREE_RESULT.replace("\"lines\":[", "\"lines\":[{\"id\":\"LINE-3\",\"loadingPercent\":1},")
        );
        for (String bad : invalid) {
            downstreamBody = bad;
            var actual = run(DEFAULT_THREE);
            assertEquals(502, actual.getStatusCode().value(), bad);
            assertEquals("SIMULATION_BAD_RESPONSE", body(actual).at("/error/code").asText());
            assertFalse(body(actual).has("buses"));
        }
        assertEquals(invalid.size(), dao.all().size());
        assertTrue(dao.all().stream().allMatch(r -> r.status() == SimulationRunStatus.SIMULATION_BAD_RESPONSE));
    }

    @Test
    void secondRoundTwoBusBodyRemainsStrictAndUnchanged() throws Exception {
        status = 200;
        downstreamBody = """
                {"caseId":"two-bus-20kv-v1","converged":true,
                 "buses":[{"id":"BUS-SLACK","voltagePu":1.0},{"id":"BUS-LOAD","voltagePu":0.9991989968543008}],
                 "lines":[{"id":"LINE-1","loadingPercent":30.16272930776494}]}
                """;
        var response = run("{\"caseId\":\"" + TWO + "\",\"loadFactor\":1.25}");
        assertEquals(200, response.getStatusCode().value());
        JsonNode publicBody = body(response);
        assertTrue(publicBody.has("loadFactor"));
        assertFalse(publicBody.has("loads"));
        assertEquals(1.25, publicBody.get("loadFactor").asDouble());
        JsonNode internal = mapper.readTree(sentBody.get());
        assertEquals(TWO, internal.get("caseId").asText());
        assertEquals(1.25, internal.get("loadFactor").asDouble());
        assertFalse(internal.has("loads"));
    }
}
