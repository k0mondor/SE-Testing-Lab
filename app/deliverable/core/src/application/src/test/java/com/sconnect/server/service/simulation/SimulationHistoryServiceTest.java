package com.sconnect.server.service.simulation;

import com.sconnect.server.common.data.id.EntityId;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.page.PageData;
import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
import com.sconnect.server.common.data.simulation.SimulationRunStatus;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.nio.charset.StandardCharsets;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

class SimulationHistoryServiceTest {
    private static final UUID TENANT = UUID.fromString("11111111-1111-1111-1111-111111111111");
    private static final UUID USER = UUID.fromString("22222222-2222-2222-2222-222222222222");
    private static final UUID RUN = UUID.fromString("33333333-3333-3333-3333-333333333333");
    private static final String CASE = "two-bus-20kv-v1";
    private static final String THREE = "three-bus-20kv-v1";
    private static final String LOADS = "[{\"busId\":\"BUS-A\",\"pMw\":1.0,\"qMvar\":0.3},"
            + "{\"busId\":\"BUS-B\",\"pMw\":1.0,\"qMvar\":0.3}]";
    private static final String SUCCESS_JSON = "{\"caseId\":\"two-bus-20kv-v1\",\"converged\":true}";

    private InMemorySimulationHistoryDao dao;
    private SimulationHistoryService service;

    @BeforeEach
    void setUp() {
        dao = new InMemorySimulationHistoryDao();
        service = new SimulationHistoryService(dao);
    }

    private SimulationHistoryRecord success(UUID tenant, UUID user, UUID run, String result) {
        return new SimulationHistoryRecord(run, tenant, user, CASE, 1.0, 1000L,
                SimulationRunStatus.SUCCESS, result, null);
    }

    @Test
    void storesSuccessAndFailureOutcomesAndScopesLookupsToTheirOwner() {
        var success = success(TENANT, USER, RUN, SUCCESS_JSON);
        var failure = new SimulationHistoryRecord(UUID.randomUUID(), TENANT, USER, CASE, 1.5, 2000L,
                SimulationRunStatus.NOT_CONVERGED, null, "NOT_CONVERGED");
        var otherUser = success(TENANT, UUID.randomUUID(), UUID.randomUUID(), SUCCESS_JSON);
        var otherTenant = success(UUID.randomUUID(), USER, UUID.randomUUID(), SUCCESS_JSON);
        for (var record : new SimulationHistoryRecord[]{success, failure, otherUser, otherTenant}) {
            service.save(record);
        }

        assertEquals(success, service.findOwned(new TenantId(TENANT), new UserId(USER), RUN));
        assertNull(service.findOwned(new TenantId(TENANT), new UserId(USER), otherUser.runId()));
        assertNull(service.findOwned(new TenantId(TENANT), new UserId(USER), otherTenant.runId()));

        PageData<SimulationHistoryRecord> page = service.findOwnedPage(
                new TenantId(TENANT), new UserId(USER), 0, SimulationHistoryService.MAX_PAGE_SIZE);
        assertEquals(2, page.getTotalElements());
        assertEquals(1, page.getTotalPages());
        assertFalse(page.hasNext());
        assertEquals(failure.runId(), page.getData().get(0).runId());
        assertEquals(RUN, page.getData().get(1).runId());
    }

    @Test
    void acceptsResultAt8192Utf8BytesAndRejectsOneByteMore() {
        String atLimit = "\"" + "x".repeat(SimulationHistoryService.MAX_RESULT_BYTES - 2) + "\"";
        assertEquals(8192, atLimit.getBytes(StandardCharsets.UTF_8).length);
        service.save(success(TENANT, USER, RUN, atLimit));
        assertEquals(1, dao.all().size());

        String overLimit = "\"" + "x".repeat(SimulationHistoryService.MAX_RESULT_BYTES - 1) + "\"";
        assertEquals(8193, overLimit.getBytes(StandardCharsets.UTF_8).length);
        var invalid = success(TENANT, USER, UUID.randomUUID(), overLimit);
        assertThrows(IllegalArgumentException.class, () -> service.save(invalid));

        String threeByteCharacters = "\"" + "界".repeat(2731) + "\"";
        assertEquals(8195, threeByteCharacters.getBytes(StandardCharsets.UTF_8).length);
        assertTrue(threeByteCharacters.length() < SimulationHistoryService.MAX_RESULT_BYTES);
        assertThrows(IllegalArgumentException.class,
                () -> service.save(success(TENANT, USER, UUID.randomUUID(), threeByteCharacters)));
        assertEquals(1, dao.all().size());
    }

    @Test
    void rejectsInvalidRecordsBeforeTheyReachTheDao() {
        assertThrows(NullPointerException.class, () -> service.save(null));
        assertThrows(NullPointerException.class, () -> service.save(
                new SimulationHistoryRecord(null, TENANT, USER, CASE, 1.0, 1000L, SimulationRunStatus.SUCCESS, SUCCESS_JSON, null)));
        assertThrows(NullPointerException.class, () -> service.save(success(null, USER, RUN, SUCCESS_JSON)));
        assertThrows(NullPointerException.class, () -> service.save(success(TENANT, null, RUN, SUCCESS_JSON)));
        assertThrows(NullPointerException.class, () -> service.save(
                new SimulationHistoryRecord(RUN, TENANT, USER, null, 1.0, 1000L, SimulationRunStatus.SUCCESS, SUCCESS_JSON, null)));
        assertThrows(NullPointerException.class, () -> service.save(
                new SimulationHistoryRecord(RUN, TENANT, USER, CASE, 1.0, 1000L, null, SUCCESS_JSON, null)));
        assertThrows(IllegalArgumentException.class, () -> service.save(success(EntityId.NULL_UUID, USER, RUN, SUCCESS_JSON)));
        assertThrows(IllegalArgumentException.class, () -> service.save(success(TENANT, EntityId.NULL_UUID, RUN, SUCCESS_JSON)));

        for (double factor : new double[]{Double.NaN, Double.POSITIVE_INFINITY, Double.NEGATIVE_INFINITY, 0.49, 1.51}) {
            var invalid = new SimulationHistoryRecord(RUN, TENANT, USER, CASE, factor, 1000L,
                    SimulationRunStatus.SUCCESS, SUCCESS_JSON, null);
            assertThrows(IllegalArgumentException.class, () -> service.save(invalid));
        }
        assertThrows(IllegalArgumentException.class, () -> service.save(success(TENANT, USER, RUN, null)));
        assertThrows(IllegalArgumentException.class, () -> service.save(
                new SimulationHistoryRecord(RUN, TENANT, USER, CASE, 1.0, 1000L,
                        SimulationRunStatus.SUCCESS, SUCCESS_JSON, "NOT_CONVERGED")));
        assertThrows(IllegalArgumentException.class, () -> service.save(
                new SimulationHistoryRecord(RUN, TENANT, USER, CASE, 1.0, 1000L,
                        SimulationRunStatus.NOT_CONVERGED, SUCCESS_JSON, "NOT_CONVERGED")));
        assertThrows(IllegalArgumentException.class, () -> service.save(
                new SimulationHistoryRecord(RUN, TENANT, USER, CASE, 1.0, 1000L,
                        SimulationRunStatus.NOT_CONVERGED, null, null)));
        assertThrows(IllegalArgumentException.class, () -> service.save(
                new SimulationHistoryRecord(RUN, TENANT, USER, CASE, 1.0, 1000L,
                        SimulationRunStatus.NOT_CONVERGED, null, "SIMULATION_TIMEOUT")));
        assertTrue(dao.all().isEmpty(), "invalid records must never reach persistence");
    }

    @Test
    void rejectsInvalidIdentityAndPageBoundsBeforeQuerying() {
        assertThrows(NullPointerException.class, () -> service.findOwned(null, new UserId(USER), RUN));
        assertThrows(NullPointerException.class, () -> service.findOwned(new TenantId(TENANT), null, RUN));
        assertThrows(NullPointerException.class, () -> service.findOwned(new TenantId(TENANT), new UserId(USER), null));
        assertThrows(IllegalArgumentException.class,
                () -> service.findOwned(TenantId.SYS_TENANT_ID, new UserId(USER), RUN));
        assertThrows(IllegalArgumentException.class,
                () -> service.findOwned(new TenantId(TENANT), new UserId(EntityId.NULL_UUID), RUN));
        assertThrows(IllegalArgumentException.class,
                () -> service.findOwnedPage(new TenantId(TENANT), new UserId(USER), -1, 20));
        assertThrows(IllegalArgumentException.class,
                () -> service.findOwnedPage(new TenantId(TENANT), new UserId(USER), 0, 0));
        assertThrows(IllegalArgumentException.class,
                () -> service.findOwnedPage(new TenantId(TENANT), new UserId(USER), 0, 101));
    }

    @Test
    void enforcesExactlyOneSnapshotKindPerCaseAndLoadsByteLimit() {
        var validSuccess = new SimulationHistoryRecord(RUN, TENANT, USER, THREE, null, LOADS, 1000L,
                SimulationRunStatus.SUCCESS, SUCCESS_JSON, null);
        service.save(validSuccess);
        assertEquals(validSuccess, service.findOwned(new TenantId(TENANT), new UserId(USER), RUN));

        for (var invalid : new SimulationHistoryRecord[]{
                new SimulationHistoryRecord(RUN, TENANT, USER, THREE, 1.0, LOADS, 1000L,
                        SimulationRunStatus.SUCCESS, SUCCESS_JSON, null),
                new SimulationHistoryRecord(RUN, TENANT, USER, THREE, null, null, 1000L,
                        SimulationRunStatus.SUCCESS, SUCCESS_JSON, null),
                new SimulationHistoryRecord(RUN, TENANT, USER, THREE, null, "   ", 1000L,
                        SimulationRunStatus.SUCCESS, SUCCESS_JSON, null),
                new SimulationHistoryRecord(RUN, TENANT, USER, THREE, null, LOADS, 1000L,
                        SimulationRunStatus.NOT_CONVERGED, null, null),
                new SimulationHistoryRecord(RUN, TENANT, USER, CASE, 1.0, LOADS, 1000L,
                        SimulationRunStatus.SUCCESS, SUCCESS_JSON, null),
                new SimulationHistoryRecord(RUN, TENANT, USER, "unknown", null, LOADS, 1000L,
                        SimulationRunStatus.SUCCESS, SUCCESS_JSON, null),
                new SimulationHistoryRecord(RUN, TENANT, USER, THREE, null, LOADS.repeat(8), 1000L,
                        SimulationRunStatus.SUCCESS, SUCCESS_JSON, null)
        }) {
            assertThrows(IllegalArgumentException.class, () -> service.save(invalid));
        }
        assertEquals(1, dao.all().size());
    }

    @Test
    void wrapsStorageFailureWithAFixedSafeMessageAndPreservesTheCause() {
        var databaseFailure = new IllegalStateException("violates simulation_history_outcome_check at secret-host");
        var failing = new SimulationHistoryService(new InMemorySimulationHistoryDao() {
            @Override
            public void save(SimulationHistoryRecord record) {
                throw databaseFailure;
            }
        });

        var error = assertThrows(SimulationHistoryPersistenceException.class,
                () -> failing.save(success(TENANT, USER, RUN, SUCCESS_JSON)));
        assertEquals("Simulation history storage failed", error.getMessage());
        assertSame(databaseFailure, error.getCause());
        assertFalse(error.getMessage().contains("simulation_history"));
        assertFalse(error.getMessage().contains("secret-host"));
    }
}
