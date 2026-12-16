package com.sconnect.server.service.simulation;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.net.ServerSocket;
import java.net.URI;
import java.net.http.HttpTimeoutException;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class SimulationClientTest {
    private final AtomicReference<String> receivedBody = new AtomicReference<>();
    private final AtomicReference<String> receivedContentType = new AtomicReference<>();
    private HttpServer server;
    private volatile int status;
    private volatile String body;
    private volatile long delayMs;

    @BeforeEach
    void setUp() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/simulate", exchange -> {
            try (exchange) {
                receivedBody.set(new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8));
                receivedContentType.set(exchange.getRequestHeaders().getFirst("Content-Type"));
                if (delayMs > 0) {
                    try {
                        Thread.sleep(delayMs);
                    } catch (InterruptedException e) {
                        Thread.currentThread().interrupt();
                        return;
                    }
                }
                byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
                exchange.sendResponseHeaders(status, bytes.length);
                exchange.getResponseBody().write(bytes);
            }
        });
        server.start();
        status = 200;
        body = "{\"ok\":true}";
        delayMs = 0;
    }

    @AfterEach
    void tearDown() {
        server.stop(0);
    }

    @Test
    void preservesEveryHttpStatusAndBodyInsteadOfCollapsingNon200Results() throws Exception {
        for (int statusCode : new int[]{200, 400, 404, 413, 415, 422, 500, 503}) {
            status = statusCode;
            body = "{\"marker\":" + statusCode + "}";
            var response = client(1000, 1000).run("{\"caseId\":\"two-bus-20kv-v1\"}");
            assertEquals(statusCode, response.statusCode());
            assertEquals(body, response.body());
        }
        assertEquals("{\"caseId\":\"two-bus-20kv-v1\"}", receivedBody.get());
        assertTrue(receivedContentType.get().startsWith("application/json"));
    }

    @Test
    void identifiesTimeoutSeparatelyFromOtherIoFailures() throws Exception {
        delayMs = 500;
        assertThrows(HttpTimeoutException.class, () -> client(1000, 100).run("{}"));

        delayMs = 0;
        int closedPort;
        try (ServerSocket socket = new ServerSocket(0)) {
            closedPort = socket.getLocalPort();
        }
        var unreachable = new SimulationClient(URI.create("http://127.0.0.1:" + closedPort + "/simulate"),
                Duration.ofMillis(500), Duration.ofSeconds(1));
        assertThrows(SimulationClient.UnavailableException.class, () -> unreachable.run("{}"));
    }

    @Test
    void totalTimeoutIncludesTheWholeResponseBodyRead() throws Exception {
        byte[] result = "{\"caseId\":\"two-bus-20kv-v1\",\"converged\":true}".getBytes(StandardCharsets.UTF_8);
        server.createContext("/slow-body", exchange -> {
            try (exchange) {
                exchange.getRequestBody().readAllBytes();
                exchange.sendResponseHeaders(200, result.length);
                var output = exchange.getResponseBody();
                output.write(result, 0, 1);
                output.flush();
                try {
                    Thread.sleep(700);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                    return;
                }
                output.write(result, 1, result.length - 1);
                output.flush();
            }
        });
        var uri = URI.create("http://127.0.0.1:" + server.getAddress().getPort() + "/slow-body");
        var slowBodyClient = new SimulationClient(uri, Duration.ofMillis(1000), Duration.ofMillis(100));
        long started = System.nanoTime();
        assertThrows(HttpTimeoutException.class, () -> slowBodyClient.run("{}"));
        long elapsedMs = Duration.ofNanos(System.nanoTime() - started).toMillis();
        assertTrue(elapsedMs < 450, "request timeout waited for the delayed body: " + elapsedMs + " ms");
        System.out.println("PASS total response timeout returned in " + elapsedMs + " ms");
    }

    private SimulationClient client(int connectMs, int requestMs) {
        URI uri = URI.create("http://127.0.0.1:" + server.getAddress().getPort() + "/simulate");
        return new SimulationClient(uri, Duration.ofMillis(connectMs), Duration.ofMillis(requestMs));
    }
}
