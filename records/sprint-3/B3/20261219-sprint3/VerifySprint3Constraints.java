import java.nio.file.Files;
import java.nio.file.Path;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.sql.Types;
import java.util.UUID;

/** Direct PostgreSQL checks for the final dual-model history constraints. */
class VerifySprint3Constraints {
    private static final UUID TENANT = UUID.fromString("00000000-0000-0000-0000-000000000011");
    private static final UUID USER = UUID.fromString("00000000-0000-0000-0000-000000000022");
    private static final String TWO = "two-bus-20kv-v1";
    private static final String THREE = "three-bus-20kv-v1";
    private static final String LOADS = "[{\"busId\":\"BUS-A\",\"pMw\":1.0,\"qMvar\":0.3},"
            + "{\"busId\":\"BUS-B\",\"pMw\":1.0,\"qMvar\":0.3}]";

    public static void main(String[] args) throws Exception {
        String password = Files.readString(Path.of(System.getenv("DB_PASSWORD_FILE"))).trim();
        try (Connection connection = DriverManager.getConnection(
                "jdbc:postgresql://127.0.0.1:28819/b2s3freshcore", "postgres", password)) {
            expectCheck("two-bus with loads snapshot", connection, TWO, 1.0, LOADS);
            expectCheck("two-bus missing factor", connection, TWO, null, null);
            expectCheck("two-bus factor out of range", connection, TWO, 1.6, null);
            expectCheck("three-bus with factor", connection, THREE, 1.0, LOADS);
            expectCheck("three-bus missing loads", connection, THREE, null, null);
            expectCheck("three-bus oversized loads", connection, THREE, null, LOADS.repeat(8));
            expectCheck("unknown case", connection, "unknown", 1.0, null);

            UUID validThree = UUID.fromString("00000000-0000-0000-0000-00000000d099");
            try {
                insert(connection, validThree, THREE, null, LOADS);
                System.out.println("PASS valid three-bus row accepted with null factor and canonical loads snapshot");
            } finally {
                try (PreparedStatement delete = connection.prepareStatement("delete from simulation_history where run_id=?")) {
                    delete.setObject(1, validThree);
                    delete.executeUpdate();
                }
            }
        }
    }

    private static void expectCheck(String label, Connection connection, String caseId, Double factor, String loads)
            throws SQLException {
        UUID id = UUID.randomUUID();
        try {
            insert(connection, id, caseId, factor, loads);
            throw new AssertionError(label + " accepted");
        } catch (SQLException expected) {
            boolean lengthRejectedByVarchar = label.contains("oversized") && "22001".equals(expected.getSQLState());
            if (!"23514".equals(expected.getSQLState()) && !lengthRejectedByVarchar) {
                throw expected;
            }
            System.out.println("PASS " + label + " rejected with SQLState " + expected.getSQLState());
        }
    }

    private static void insert(Connection connection, UUID id, String caseId, Double factor, String loads)
            throws SQLException {
        try (PreparedStatement insert = connection.prepareStatement("""
                INSERT INTO simulation_history
                    (run_id, tenant_id, user_id, case_id, load_factor, loads_json, created_at, status, result_json, error_code)
                VALUES (?, ?, ?, ?, ?, ?, ?, 'SUCCESS', '{}', NULL)
                """)) {
            insert.setObject(1, id);
            insert.setObject(2, TENANT);
            insert.setObject(3, USER);
            insert.setString(4, caseId);
            if (factor == null) insert.setNull(5, Types.DOUBLE); else insert.setDouble(5, factor);
            insert.setString(6, loads);
            insert.setLong(7, 1797667200000L);
            insert.executeUpdate();
        }
    }
}
