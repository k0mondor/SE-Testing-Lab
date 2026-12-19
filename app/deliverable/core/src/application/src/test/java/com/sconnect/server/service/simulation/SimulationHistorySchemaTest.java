package com.sconnect.server.service.simulation;

import com.sconnect.server.common.data.simulation.SimulationRunStatus;
import com.sconnect.server.service.install.lts.V4_4_2_0Migration;
import com.sconnect.server.service.install.lts.V4_4_3_0Migration;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

import static org.junit.jupiter.api.Assertions.*;

class SimulationHistorySchemaTest {
    private static final String CREATE_TABLE = "CREATE TABLE IF NOT EXISTS simulation_history (";

    private static Path moduleDir() {
        Path basedir = Path.of(System.getProperty("basedir", System.getProperty("user.dir")));
        if (Files.exists(basedir.resolve("src/main/data"))) {
            return basedir;
        }
        Path fromRoot = Path.of("app/deliverable/core/src/application").toAbsolutePath();
        if (Files.exists(fromRoot.resolve("src/main/data"))) {
            return fromRoot;
        }
        throw new IllegalStateException("cannot locate application module from " + basedir);
    }

    private static String normalized(String value) {
        return value.replaceAll("\\s+", " ").trim();
    }

    private static String tableDdl(String sql) {
        int start = sql.indexOf(CREATE_TABLE);
        assertTrue(start >= 0, "simulation_history table missing");
        int end = sql.indexOf(");", start);
        assertTrue(end > start, "simulation_history table is not terminated");
        return normalized(sql.substring(start, end + 2));
    }

    @Test
    void freshInstallDeclaresDualModelInputAndKeepsOwnershipIndexes() throws IOException {
        Path module = moduleDir();
        Path daoResources = module.getParent().resolve("dao/src/main/resources/sql");
        String fresh = Files.readString(daoResources.resolve("schema-entities.sql"));
        String indexes = Files.readString(daoResources.resolve("schema-entities-idx.sql"));
        String table = tableDdl(fresh);

        assertTrue(table.contains("load_factor DOUBLE PRECISION,"), "final schema must allow null for three-bus rows");
        assertTrue(table.contains("loads_json VARCHAR(512)"));
        assertTrue(table.contains("CONSTRAINT simulation_history_case_input_check"));
        assertTrue(table.contains("case_id = 'two-bus-20kv-v1' AND load_factor IS NOT NULL"));
        assertTrue(table.contains("case_id = 'three-bus-20kv-v1' AND load_factor IS NULL AND loads_json IS NOT NULL"));
        assertTrue(table.contains("octet_length(loads_json) <= 512"));
        assertTrue(table.contains("octet_length(result_json) <= 8192"));
        assertTrue(table.contains("error_code = status"));
        for (var status : SimulationRunStatus.values()) {
            assertTrue(table.contains("'" + status.name() + "'"), status.name());
        }
        assertFalse(table.contains("simulation_history_load_factor_check"), "old unconditional constraint would reject three-bus");
        assertTrue(indexes.contains("idx_simulation_history_owner_page"));
        assertTrue(indexes.contains("idx_simulation_history_owner_run"));
        assertEquals("4.4.2.0", new V4_4_2_0Migration().getVersion());
        assertEquals("4.4.3.0", new V4_4_3_0Migration().getVersion());
    }

    @Test
    void upgradeEvolvesTheReleasedFourFourTwoTableWithoutRewritingHistoricalSlots() throws IOException {
        Path module = moduleDir();
        String oldTable = Files.readString(module.resolve("src/main/data/upgrade/lts/4.4.2.0/schema_update.sql"));
        String upgrade = normalized(Files.readString(module.resolve("src/main/data/upgrade/lts/4.4.3.0/schema_update.sql")));

        assertTrue(oldTable.contains("load_factor DOUBLE PRECISION NOT NULL"));
        assertFalse(oldTable.contains("loads_json"));
        assertFalse(oldTable.contains("simulation_history_case_input_check"));
        assertTrue(upgrade.contains("ALTER TABLE simulation_history ADD COLUMN IF NOT EXISTS loads_json VARCHAR(512)"));
        assertTrue(upgrade.contains("ALTER TABLE simulation_history ALTER COLUMN load_factor DROP NOT NULL"));
        assertTrue(upgrade.contains("DROP CONSTRAINT IF EXISTS simulation_history_load_factor_check"));
        assertTrue(upgrade.contains("DROP CONSTRAINT IF EXISTS simulation_history_case_input_check"));
        assertTrue(upgrade.contains("ADD CONSTRAINT simulation_history_case_input_check CHECK"));
        assertTrue(upgrade.contains("case_id = 'two-bus-20kv-v1' AND load_factor IS NOT NULL"));
        assertTrue(upgrade.contains("case_id = 'three-bus-20kv-v1' AND load_factor IS NULL AND loads_json IS NOT NULL"));
        String historical = Files.readString(module.resolve("src/main/data/upgrade/lts/4.4.1.0/schema_update.sql"));
        assertFalse(historical.contains("simulation_history"));
    }
}
