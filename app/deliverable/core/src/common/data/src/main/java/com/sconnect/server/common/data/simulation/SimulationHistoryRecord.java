package com.sconnect.server.common.data.simulation;

import java.io.Serializable;
import java.util.UUID;

/** Persisted outcome of an accepted simulation request. Rejected requests never reach this model. */
public record SimulationHistoryRecord(
        UUID runId,
        UUID tenantId,
        UUID userId,
        String caseId,
        Double loadFactor,
        String loadsJson,
        long createdAt,
        SimulationRunStatus status,
        String resultJson,
        String errorCode) implements Serializable {

    /** Two-bus source compatibility for the immutable magnitude snapshot persisted since Sprint 2. */
    public SimulationHistoryRecord(UUID runId, UUID tenantId, UUID userId, String caseId, double loadFactor,
                                   long createdAt, SimulationRunStatus status, String resultJson, String errorCode) {
        this(runId, tenantId, userId, caseId, loadFactor, null, createdAt, status, resultJson, errorCode);
    }
}
