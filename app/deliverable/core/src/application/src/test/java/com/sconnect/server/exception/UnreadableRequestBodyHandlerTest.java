package com.sconnect.server.exception;

import com.sconnect.server.common.data.User;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpInputMessage;
import org.springframework.http.MediaType;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import static org.hamcrest.Matchers.containsString;
import static org.hamcrest.Matchers.not;
import static org.mockito.Mockito.mock;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.content;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

class UnreadableRequestBodyHandlerTest {
    private static final String TENANT = "11111111-1111-1111-1111-111111111111";
    private static MockMvc mvc;

    @RestController
    @RequestMapping("/api")
    static class UserBodyProbeController {
        @PostMapping("/user")
        User save(@RequestBody User user) {
            return user;
        }

        @PostMapping("/wrapped")
        void wrapped() {
            throw new RuntimeException(new IllegalStateException(new HttpMessageNotReadableException(
                    "TextNode cannot be cast to ObjectNode at internal.parser.Location", mock(HttpInputMessage.class))));
        }
    }

    @BeforeAll
    static void setUp() {
        mvc = MockMvcBuilders.standaloneSetup(new UserBodyProbeController())
                .setControllerAdvice(new SconnectErrorResponseHandler()).build();
    }

    @Test
    void wronglyTypedOrMalformedBodiesReturnOnlyTheStableSafe400Body() throws Exception {
        for (String invalid : new String[]{
                "{\"tenantId\":\"" + TENANT + "\"}",
                "{\"tenantId\":123}",
                "{\"tenantId\":[]}",
                "{\"tenantId\":{\"id\":\"not-a-uuid\",\"entityType\":\"TENANT\"}}",
                "{\"tenantId\":",
        }) {
            mvc.perform(post("/api/user").contentType(MediaType.APPLICATION_JSON).content(invalid))
                    .andExpect(status().isBadRequest())
                    .andExpect(jsonPath("$.message").value("Invalid request body"))
                    .andExpect(jsonPath("$.errorCode").value(31))
                    .andExpect(content().string(not(containsString("TextNode"))))
                    .andExpect(content().string(not(containsString("ObjectNode"))))
                    .andExpect(content().string(not(containsString("Jackson"))))
                    .andExpect(content().string(not(containsString("JSON parse error"))));
        }
    }

    @Test
    void correctlyShapedTenantObjectStillReachesTheController() throws Exception {
        String valid = "{\"email\":\"ok@example.invalid\",\"authority\":\"SIMULATION_ENGINEER\","
                + "\"tenantId\":{\"id\":\"" + TENANT + "\",\"entityType\":\"TENANT\"}}";
        mvc.perform(post("/api/user").contentType(MediaType.APPLICATION_JSON).content(valid))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.email").value("ok@example.invalid"))
                .andExpect(jsonPath("$.tenantId.id").value(TENANT));
    }

    @Test
    void wrappedParserFailureAtGenericAdviceEntryStillReturnsOnlyTheFixedSafe400() throws Exception {
        mvc.perform(post("/api/wrapped").contentType(MediaType.APPLICATION_JSON).content("{}"))
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.message").value("Invalid request body"))
                .andExpect(jsonPath("$.errorCode").value(31))
                .andExpect(content().string(not(containsString("TextNode"))))
                .andExpect(content().string(not(containsString("ObjectNode"))))
                .andExpect(content().string(not(containsString("internal.parser"))));
    }
}
