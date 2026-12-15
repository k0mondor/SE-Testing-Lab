package com.sconnect.server.controller;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.net.URI;
import java.nio.charset.StandardCharsets;

import static org.junit.jupiter.api.Assertions.assertEquals;

class G0ContractRedTest {
    private final ObjectMapper mapper = new ObjectMapper();
    private HttpServer downstream;
    private SimulationController controller;
    private volatile int status;
    private volatile String response;

    @BeforeEach
    void setUp() throws Exception {
        downstream = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        downstream.createContext("/run", exchange -> {
            exchange.getRequestBody().readAllBytes();
            byte[] bytes = response.getBytes(StandardCharsets.UTF_8);
            exchange.sendResponseHeaders(status, bytes.length);
            exchange.getResponseBody().write(bytes);
            exchange.close();
        });
        downstream.start();
        controller = new SimulationController(mapper,
                URI.create("http://127.0.0.1:" + downstream.getAddress().getPort() + "/run"), 1000, 2000);
        status = 200;
        response = validEnvelope("1.0", "0.9991989968543008", "LINE-1", "30.16272930776498");
    }

    @AfterEach
    void tearDown() {
        downstream.stop(0);
    }

    @Test
    void unknownCaseUsesTheConfirmed404Contract() {
        var actual = controller.run(mapper.createObjectNode().put("caseId", "missing"));
        assertEquals(404, actual.getStatusCode().value());
        assertEquals("UNKNOWN_CASE", mapper.valueToTree(actual.getBody()).at("/error/code").asText());
    }

    @Test
    void downstream503KeepsServiceUnavailableInsteadOfBecomingBadGateway() {
        status = 503;
        response = "{\"error\":{\"code\":\"INTERNAL_ERROR\",\"message\":\"internal.invalid secret\"}}";
        var actual = controller.run(mapper.createObjectNode());
        assertEquals(503, actual.getStatusCode().value());
        assertEquals("SIMULATION_UNAVAILABLE", mapper.valueToTree(actual.getBody()).at("/error/code").asText());
    }

    @Test
    void invalid200CannotBecomeBusinessSuccess() {
        response = validEnvelope("1.0", "0.9991989968543008", "LINE-1", "30.16272930776498")
                .replace("\"BUS-LOAD\"", "\"BUS-SLACK\"");
        var actual = controller.run(mapper.createObjectNode());
        assertEquals(502, actual.getStatusCode().value());
        assertEquals("SIMULATION_BAD_RESPONSE", mapper.valueToTree(actual.getBody()).at("/error/code").asText());
    }

    private static String validEnvelope(String slack, String load, String lineId, String loading) {
        return """
                {"caseId":"two-bus-20kv-v1","converged":true,
                 "buses":[{"id":"BUS-SLACK","voltagePu":%s},{"id":"BUS-LOAD","voltagePu":%s}],
                 "lines":[{"id":"%s","loadingPercent":%s}]}
                """.formatted(slack, load, lineId, loading);
    }
}
