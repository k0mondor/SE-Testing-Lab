package com.sconnect.server.controller;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.aop.framework.ProxyFactory;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.authentication.TestingAuthenticationToken;
import org.springframework.security.authorization.method.AuthorizationManagerBeforeMethodInterceptor;
import org.springframework.security.core.context.SecurityContextHolder;

import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class SimulationControllerTest {
    private static final String CASE = "two-bus-20kv-v1";
    private static final String REQUEST = "{\"caseId\":\"" + CASE + "\"}";
    private static final String VALID = """
            {"caseId":"two-bus-20kv-v1","converged":true,
             "buses":[{"id":"BUS-LOAD","voltagePu":0.9991989968543008},
                      {"id":"BUS-SLACK","voltagePu":1.0}],
             "lines":[{"id":"LINE-1","loadingPercent":30.16272930776498}]}
            """;

    private final ObjectMapper mapper = new ObjectMapper();
    public record TestTenant(boolean nullUid) {
        public boolean isNullUid() {
            return nullUid;
        }
    }

    public record TestPrincipal(UUID id, TestTenant tenantId) {
    }

    private final TestPrincipal principal = new TestPrincipal(UUID.randomUUID(), new TestTenant(false));
    private HttpServer downstream;
    private SimulationController controller;
    private volatile String response;
    private volatile int calls;
    private volatile int status;
    private volatile long delayMs;
    private volatile long bodyDelayMs;

    @BeforeEach
    void setup() throws Exception {
        downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        downstream.createContext("/run", exchange -> {
            try (exchange) {
                calls++;
                if (delayMs > 0) {
                    try {
                        Thread.sleep(delayMs);
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                        return;
                    }
                }
                exchange.getRequestBody().readAllBytes();
                byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
                exchange.sendResponseHeaders(status, bytes.length);
                var output = exchange.getResponseBody();
                if (bodyDelayMs > 0 && bytes.length > 0) {
                    output.write(bytes, 0, 1);
                    output.flush();
                    try {
                        Thread.sleep(bodyDelayMs);
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                        return;
                    }
                    output.write(bytes, 1, bytes.length - 1);
                } else {
                    output.write(bytes);
                }
                output.flush();
            }
        });
        downstream.start();
        status = 200;
        response = VALID;
        bodyDelayMs = 0;
        controller = controllerFor(1000, 2000);
    }

    @AfterEach
    void stop() {
        Thread.interrupted();
        SecurityContextHolder.clearContext();
        downstream.stop(0);
    }

    private SimulationController controllerFor(int connectMs, int requestMs) {
        URI uri = URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run");
        return new SimulationController(mapper, uri, connectMs, requestMs);
    }

    private ResponseEntity<?> run(String json) {
        return controller.handle(json.getBytes(StandardCharsets.UTF_8));
    }

    private JsonNode body(ResponseEntity<?> response) {
        return mapper.valueToTree(response.getBody());
    }

    private void assertError(ResponseEntity<?> actual, int expectedStatus, String expectedCode, String expectedMessage) {
        assertEquals(expectedStatus, actual.getStatusCode().value());
        JsonNode body = body(actual);
        assertEquals(1, body.size());
        assertTrue(body.has("error"));
        assertEquals(expectedCode, body.at("/error/code").asText());
        assertEquals(expectedMessage, body.at("/error/message").asText());
        String serialized = body.toString();
        assertFalse(serialized.contains("internal.invalid"));
        assertFalse(serialized.contains("secret-token"));
        assertFalse(serialized.contains("http://"));
    }

    private static String errorBody(String code) {
        return "{\"error\":{\"code\":\"" + code
                + "\",\"message\":\"internal.invalid secret-token http://downstream\"}}";
    }

    @Test
    void methodSecurityDeniesOtherRolesAndInvalidTenantBeforeDispatch() {
        var factory = new ProxyFactory(controller);
        factory.setProxyTargetClass(true);
        factory.addAdvisor(AuthorizationManagerBeforeMethodInterceptor.preAuthorize());
        var secured = (SimulationController) factory.getProxy();
        byte[] request = REQUEST.getBytes(StandardCharsets.UTF_8);
        for (String role : new String[]{"CUSTOMER_USER", "SYS_ADMIN", "TENANT_ADMIN"}) {
            SecurityContextHolder.getContext().setAuthentication(new TestingAuthenticationToken(principal, null, role));
            assertThrows(AccessDeniedException.class,
                    () -> secured.run(MediaType.APPLICATION_JSON_VALUE, request));
        }
        var invalidTenant = new TestPrincipal(UUID.randomUUID(), new TestTenant(true));
        SecurityContextHolder.getContext().setAuthentication(
                new TestingAuthenticationToken(invalidTenant, null, "SIMULATION_ENGINEER"));
        assertThrows(AccessDeniedException.class,
                () -> secured.run(MediaType.APPLICATION_JSON_VALUE, request));
        assertEquals(0, calls);

        SecurityContextHolder.getContext().setAuthentication(
                new TestingAuthenticationToken(principal, null, "SIMULATION_ENGINEER"));
        assertEquals(200, secured.run(MediaType.APPLICATION_JSON_VALUE, request).getStatusCode().value());
        assertEquals(1, calls);
    }

    @Test
    void fixedCaseReturnsOnlyTheConfirmedPublicShapeAndUniqueRunIds() {
        var first = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8));
        var second = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8));

        assertEquals(200, first.getStatusCode().value());
        JsonNode body = body(first);
        assertEquals(5, body.size());
        for (String field : List.of("runId", "caseId", "converged", "buses", "lines")) {
            assertTrue(body.has(field));
        }
        UUID firstRun = UUID.fromString(body.get("runId").asText());
        UUID secondRun = UUID.fromString(body(second).get("runId").asText());
        assertNotEquals(firstRun, secondRun);
        assertEquals(CASE, body.get("caseId").asText());
        assertTrue(body.get("converged").booleanValue());
        assertEquals(2, body.get("buses").size());
        assertEquals(1, body.get("lines").size());
        assertEquals(1.0, body.at("/buses/1/voltagePu").asDouble());
        assertEquals(30.16272930776498, body.at("/lines/0/loadingPercent").asDouble());
        assertFalse(body.has("diagnostics"));
        assertEquals(2, calls);
    }

    @Test
    void requestAcceptsOnlyTheExactKnownCaseObject() {
        for (String invalid : new String[]{
                "", " ", "null", "[]", "1", "\"two-bus-20kv-v1\"", "{}",
                "{\"caseId\":null}", "{\"caseId\":1}", "{\"caseId\":true}", "{\"caseId\":\"\"}",
                "{\"caseId\":\"   \"}",
                "{\"caseId\":\"" + CASE + "\",\"tenantId\":\"forged\"}",
                "{\"caseId\":\"" + CASE + "\",\"userId\":\"forged\"}",
                "{\"caseId\":\"" + CASE + "\",\"loadMultiplier\":1}",
                "{\"caseId\":\"" + CASE + "\",\"caseId\":\"" + CASE + "\"}",
                "{\"caseId\":\"" + CASE + "\"} {}",
                "{\"caseId\":\"" + CASE + "\"}}" ,
                "{\"caseId\":\"" + CASE + "\",}",
        }) {
            assertError(run(invalid), 400, "INVALID_INPUT", "输入参数错误");
        }
        assertError(controller.handle(null), 400, "INVALID_INPUT", "输入参数错误");
        assertError(controller.handle(new byte[]{(byte) 0xC3, (byte) 0x28}), 400, "INVALID_INPUT", "输入参数错误");
        assertError(run("{\"caseId\":\"missing\"}"), 404, "UNKNOWN_CASE", "算例不存在");
        assertError(run("{\"caseId\":\"TWO-BUS-20KV-V1\"}"), 404, "UNKNOWN_CASE", "算例不存在");
        assertError(run("{\"caseId\":\" " + CASE + "\"}"), 404, "UNKNOWN_CASE", "算例不存在");
        assertEquals(0, calls);
    }

    @Test
    void enforcesExactly4096RequestBytes() {
        byte[] canonical = REQUEST.getBytes(StandardCharsets.UTF_8);
        byte[] atLimit = new byte[4096];
        System.arraycopy(canonical, 0, atLimit, 0, canonical.length);
        java.util.Arrays.fill(atLimit, canonical.length, atLimit.length, (byte) ' ');
        assertEquals(200, controller.handle(atLimit).getStatusCode().value());
        assertEquals(1, calls);

        byte[] overLimit = java.util.Arrays.copyOf(atLimit, 4097);
        overLimit[4096] = ' ';
        assertError(controller.handle(overLimit), 413, "PAYLOAD_TOO_LARGE", "请求体过大");
        assertEquals(1, calls);
    }

    @Test
    void acceptsOnlyApplicationJsonMediaType() {
        byte[] request = REQUEST.getBytes(StandardCharsets.UTF_8);
        for (String contentType : new String[]{
                null, "", "text/plain", "application/json-patch+json"
        }) {
            var actual = controller.run(contentType, request);
            assertEquals(415, actual.getStatusCode().value(), String.valueOf(contentType));
            assertError(actual, 415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误");
        }
        assertEquals(200, controller.run("application/json;charset=UTF-8", request).getStatusCode().value());
        assertEquals(1, calls);
    }

    @Test
    void mapsEveryConfirmedDownstreamBusinessStatusWithoutLeakingDiagnostics() {
        assertMapped(400, errorBody("INVALID_INPUT"), 400, "INVALID_INPUT", "输入参数错误");
        assertMapped(404, errorBody("UNKNOWN_CASE"), 404, "UNKNOWN_CASE", "算例不存在");
        assertMapped(413, errorBody("PAYLOAD_TOO_LARGE"), 413, "PAYLOAD_TOO_LARGE", "请求体过大");
        assertMapped(415, errorBody("UNSUPPORTED_MEDIA_TYPE"), 415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误");
        assertMapped(422, errorBody("NOT_CONVERGED"), 422, "NOT_CONVERGED", "仿真未收敛");
        assertMapped(500, errorBody("INTERNAL_ERROR"), 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
        assertMapped(503, "{\"error\":{\"message\":\"http://internal.invalid secret-token\"}}",
                503, "SIMULATION_UNAVAILABLE", "仿真服务不可用");

        for (var mismatch : new Object[][]{
                {400, errorBody("UNKNOWN_CASE")},
                {404, errorBody("INVALID_INPUT")},
                {413, errorBody("INTERNAL_ERROR")},
                {415, "{}"},
                {422, errorBody("INTERNAL_ERROR")},
                {400, "malformed"},
                {201, VALID},
                {418, errorBody("NOT_CONVERGED")},
        }) {
            assertMapped((int) mismatch[0], (String) mismatch[1],
                    502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
        }
    }

    private void assertMapped(int downstreamStatus, String downstreamBody,
                              int coreStatus, String code, String message) {
        status = downstreamStatus;
        response = downstreamBody;
        assertError(run(REQUEST), coreStatus, code, message);
    }

    @Test
    void rejectsEveryInvalidHttp200ShapeAsBadResponse() {
        List<String> invalid = List.of(
                "", "null", "[]", "{}", "malformed", "{} {}",
                VALID.replace("\"caseId\":\"two-bus-20kv-v1\"", "\"caseId\":\"other\""),
                VALID.replace("\"converged\":true", "\"converged\":false"),
                VALID.replace("\"converged\":true", "\"converged\":\"true\""),
                VALID.replace("\"converged\":true", "\"converged\":1"),
                VALID.replace("\"lines\":", "\"diagnostics\":\"secret-token\",\"lines\":"),
                "{\"caseId\":\"two-bus-20kv-v1\",\"converged\":true,\"buses\":[],"
                        + "\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]}",
                "{\"caseId\":\"two-bus-20kv-v1\",\"converged\":true,"
                        + "\"buses\":[{\"id\":\"BUS-SLACK\",\"voltagePu\":1.0}],"
                        + "\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]}",
                VALID.replace("\"BUS-LOAD\"", "\"BUS-SLACK\""),
                VALID.replace("\"BUS-LOAD\"", "\"BUS-EXTRA\""),
                VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":true"),
                VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":\"1.0\""),
                VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":null"),
                VALID.replace("\"voltagePu\":1.0", "\"voltagePu\":1e400"),
                VALID.replace("\"id\":\"LINE-1\"", "\"id\":\"LINE-2\""),
                VALID.replace("\"loadingPercent\":30.16272930776498", "\"loadingPercent\":true"),
                VALID.replace("\"loadingPercent\":30.16272930776498", "\"loadingPercent\":\"30\""),
                VALID.replace("\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]", "\"lines\":[]"),
                VALID.replace("\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16272930776498}]",
                        "\"lines\":[{\"id\":\"LINE-1\",\"loadingPercent\":30.16},{\"id\":\"LINE-1\",\"loadingPercent\":30.16}]")
        );
        for (String invalidResponse : invalid) {
            status = 200;
            response = invalidResponse;
            var actual = run(REQUEST);
            assertEquals(502, actual.getStatusCode().value(), invalidResponse);
            assertError(actual, 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败");
            JsonNode body = body(actual);
            assertFalse(body.has("runId"));
            assertFalse(body.has("buses"));
            assertFalse(body.has("lines"));
        }
    }

    @Test
    void requestTimeoutMapsTo504AndInterruptedRequestRestoresTheInterruptFlag() {
        delayMs = 500;
        var timedOut = controllerFor(1000, 100).handle(REQUEST.getBytes(StandardCharsets.UTF_8));
        assertError(timedOut, 504, "SIMULATION_TIMEOUT", "请求超时");

        delayMs = 0;
        Thread.currentThread().interrupt();
        var interrupted = controller.handle(REQUEST.getBytes(StandardCharsets.UTF_8));
        assertError(interrupted, 503, "SIMULATION_UNAVAILABLE", "仿真服务不可用");
        assertTrue(Thread.currentThread().isInterrupted());
        Thread.interrupted();
    }

    @Test
    void delayedResponseBodyStillHonorsTheTotalRequestTimeout() {
        bodyDelayMs = 500;
        long started = System.nanoTime();
        var actual = controllerFor(1000, 100).handle(REQUEST.getBytes(StandardCharsets.UTF_8));
        long elapsedMs = java.time.Duration.ofNanos(System.nanoTime() - started).toMillis();
        assertTrue(elapsedMs < 450, "controller waited for the delayed body: " + elapsedMs + " ms");
        System.out.println("PASS total response timeout returned in " + elapsedMs + " ms");
        assertError(actual, 504, "SIMULATION_TIMEOUT", "请求超时");
    }
}
