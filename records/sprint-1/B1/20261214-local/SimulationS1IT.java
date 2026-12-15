package com.sconnect.server.controller;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.Test;
import java.net.URI;
import static org.junit.jupiter.api.Assertions.*;

class SimulationS1IT {
    @Test
    void runFixedCaseAgainstRealService() throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        var controller = new SimulationController(mapper, URI.create(System.getenv("S1_ENDPOINT")), 2000, 10000);
        var result = controller.run(mapper.createObjectNode());
        assertEquals(200, result.getStatusCode().value(), String.valueOf(result.getBody()));
        JsonNode body = mapper.valueToTree(result.getBody());
        assertEquals("two-bus-20kv-v1", body.path("caseId").asText());
        assertTrue(body.path("converged").asBoolean());
        assertEquals(2, body.path("buses").size());
        assertEquals(1, body.path("lines").size());
        var reference = mapper.readTree(new java.io.File(System.getenv("S1_REFERENCE")));
        for (JsonNode bus : body.path("buses")) {
            var expected = reference.path("reference").path("buses").required(bus.required("id").asText());
            assertEquals(expected.asDouble(), bus.required("voltagePu").asDouble(),
                    reference.at("/absoluteTolerances/voltagePu").asDouble());
        }
        var line = body.path("lines").get(0);
        var expected = reference.path("reference").path("lines").required(line.required("id").asText());
        assertEquals(expected.asDouble(), line.required("loadingPercent").asDouble(),
                reference.at("/absoluteTolerances/loadingPercentagePoints").asDouble());
        System.out.println(mapper.writeValueAsString(body));
    }
}
