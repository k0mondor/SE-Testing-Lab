package com.sconnect.server.controller;

import com.sconnect.server.common.data.exception.SconnectErrorCode;
import com.sconnect.server.common.data.exception.SconnectException;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpInputMessage;
import org.springframework.http.converter.HttpMessageNotReadableException;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.mock;

class BaseControllerExceptionMappingTest {
    private static class ProbeController extends BaseController {
    }

    @Test
    void classTypingFailureIsAStableClientErrorInsteadOf500WithParserDetails() {
        HttpMessageNotReadableException parserFailure = new HttpMessageNotReadableException(
                "JSON parse error: TextNode cannot be cast to ObjectNode at internal.parser.Location",
                mock(HttpInputMessage.class));

        SconnectException mapped = new ProbeController().handleException(parserFailure);

        assertEquals(SconnectErrorCode.BAD_REQUEST_PARAMS, mapped.getErrorCode());
        assertEquals("Invalid request body", mapped.getMessage());

        var deeplyWrapped = new RuntimeException(new IllegalStateException(parserFailure));
        SconnectException wrappedMapping = new ProbeController().handleException(deeplyWrapped);
        assertEquals(SconnectErrorCode.BAD_REQUEST_PARAMS, wrappedMapping.getErrorCode());
        assertEquals("Invalid request body", wrappedMapping.getMessage());
    }
}
