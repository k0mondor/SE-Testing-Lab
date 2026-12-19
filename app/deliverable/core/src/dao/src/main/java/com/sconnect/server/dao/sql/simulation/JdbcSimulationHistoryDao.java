package com.sconnect.server.dao.sql.simulation;

import com.sconnect.server.common.data.page.PageData;
import com.sconnect.server.common.data.simulation.SimulationHistoryRecord;
import com.sconnect.server.common.data.simulation.SimulationRunStatus;
import com.sconnect.server.dao.simulation.SimulationHistoryDao;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Repository;
import org.springframework.transaction.annotation.Transactional;

import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.List;
import java.util.UUID;

@Repository
public class JdbcSimulationHistoryDao implements SimulationHistoryDao {

    private static final String INSERT = """
            INSERT INTO simulation_history
                (run_id, tenant_id, user_id, case_id, load_factor, loads_json, created_at, status, result_json, error_code)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """;

    private static final String SELECT_OWNED = """
            SELECT run_id, tenant_id, user_id, case_id, load_factor, loads_json, created_at, status, result_json, error_code
            FROM simulation_history
            WHERE tenant_id = ? AND user_id = ? AND run_id = ?
            """;

    private static final String SELECT_PAGE = """
            SELECT run_id, tenant_id, user_id, case_id, load_factor, loads_json, created_at, status, result_json, error_code
            FROM simulation_history
            WHERE tenant_id = ? AND user_id = ?
            ORDER BY created_at DESC, run_id DESC
            LIMIT ? OFFSET ?
            """;

    private static final String COUNT_OWNED = """
            SELECT COUNT(*) FROM simulation_history WHERE tenant_id = ? AND user_id = ?
            """;

    private final JdbcTemplate jdbcTemplate;

    public JdbcSimulationHistoryDao(JdbcTemplate jdbcTemplate) {
        this.jdbcTemplate = jdbcTemplate;
    }

    @Override
    @Transactional
    public void save(SimulationHistoryRecord record) {
        jdbcTemplate.update(INSERT,
                record.runId(), record.tenantId(), record.userId(), record.caseId(),
                record.loadFactor(), record.loadsJson(), record.createdAt(), record.status().name(),
                record.resultJson(), record.errorCode());
    }

    @Override
    public SimulationHistoryRecord findOwned(UUID tenantId, UUID userId, UUID runId) {
        List<SimulationHistoryRecord> rows = jdbcTemplate.query(SELECT_OWNED, this::mapRow, tenantId, userId, runId);
        return rows.isEmpty() ? null : rows.get(0);
    }

    @Override
    public PageData<SimulationHistoryRecord> findOwnedPage(UUID tenantId, UUID userId, int page, int pageSize) {
        Long count = jdbcTemplate.queryForObject(COUNT_OWNED, Long.class, tenantId, userId);
        long totalElements = count == null ? 0 : count;
        int totalPages = totalElements == 0 ? 0 : Math.toIntExact((totalElements + pageSize - 1) / pageSize);
        long offset = Math.multiplyExact((long) page, pageSize);
        List<SimulationHistoryRecord> data = offset >= totalElements
                ? List.of()
                : jdbcTemplate.query(SELECT_PAGE, this::mapRow, tenantId, userId, pageSize, offset);
        return new PageData<>(data, totalPages, totalElements, (long) page + 1 < totalPages);
    }

    private SimulationHistoryRecord mapRow(ResultSet rs, int rowNum) throws SQLException {
        return new SimulationHistoryRecord(
                rs.getObject("run_id", UUID.class),
                rs.getObject("tenant_id", UUID.class),
                rs.getObject("user_id", UUID.class),
                rs.getString("case_id"),
                rs.getObject("load_factor", Double.class),
                rs.getString("loads_json"),
                rs.getLong("created_at"),
                SimulationRunStatus.valueOf(rs.getString("status")),
                rs.getString("result_json"),
                rs.getString("error_code"));
    }
}
