package com.sconnect.server.service.simulation;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.http.HttpTimeoutException;
import java.time.Duration;

/** The endpoint comes from service configuration. Callers supply validated JSON. */
public final class SimulationClient {
    private final HttpClient client;
    private final URI endpoint;
    private final Duration requestTimeout;

    public SimulationClient(URI endpoint, Duration connectTimeout, Duration requestTimeout) {
        this.client = HttpClient.newBuilder().connectTimeout(connectTimeout).build();
        this.endpoint = endpoint;
        this.requestTimeout = requestTimeout;
    }

    public String run(String json) throws IOException, InterruptedException {
        HttpRequest request = HttpRequest.newBuilder(endpoint)
                .timeout(requestTimeout)
                .header("Content-Type", "application/json")
                .header("Accept", "application/json")
                .POST(HttpRequest.BodyPublishers.ofString(json))
                .build();
        HttpResponse<String> response;
        try {
            response = client.send(request, HttpResponse.BodyHandlers.ofString());
        } catch (HttpTimeoutException e) {
            throw new HttpTimeoutException("Simulation service timed out");
        } catch (IOException e) {
            throw new IOException("Simulation service unavailable");
        }
        if (response.statusCode() != 200) {
            throw new IOException("Simulation service returned an unsuccessful response");
        }
        return response.body();
    }
}
