import com.sconnect.server.service.simulation.SimulationClient;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.net.InetSocketAddress;
import java.net.URI;
import java.net.http.HttpTimeoutException;
import java.nio.charset.StandardCharsets;
import java.time.Duration;

class SimulationClientCheck {
    public static void main(String[] args) throws Exception {
        var server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/run", exchange -> {
            try (exchange) {
                var body = new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
                if (!exchange.getRequestMethod().equals("POST")) throw new AssertionError();
                if (body.equals("2")) {
                    try { Thread.sleep(500); } catch (InterruptedException e) { Thread.currentThread().interrupt(); }
                }
                var result = (body.equals("1") ? "private diagnostic" : "{}").getBytes(StandardCharsets.UTF_8);
                exchange.sendResponseHeaders(body.equals("1") ? 503 : 200, result.length);
                exchange.getResponseBody().write(result);
            }
        });
        server.start();
        try {
            var uri = URI.create("http://127.0.0.1:" + server.getAddress().getPort() + "/run");
            var client = new SimulationClient(uri, Duration.ofSeconds(1), Duration.ofSeconds(2));
            if (!client.run("0").equals("{}")) throw new AssertionError();
            System.out.println("PASS HTTP 200 response");
            try {
                client.run("1");
                throw new AssertionError();
            } catch (IOException expected) {
                if (!"Simulation service returned an unsuccessful response".equals(expected.getMessage())) throw expected;
            }
            System.out.println("PASS HTTP 503 sanitized failure");
            try {
                new SimulationClient(uri, Duration.ofSeconds(1), Duration.ofMillis(100)).run("2");
                throw new AssertionError();
            } catch (HttpTimeoutException expected) {
                System.out.println("PASS request timeout");
            }
        } finally {
            server.stop(0);
        }
    }
}
