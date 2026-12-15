import com.sconnect.server.common.data.security.Authority;

class AuthorityCheck {
    public static void main(String[] args) {
        var engineer = Authority.parse("SIMULATION_ENGINEER");
        if (engineer == null || engineer.getCode() != 3) throw new AssertionError("Engineer role missing");
        if (Authority.parse("SYS_ADMIN") != Authority.SYS_ADMIN || Authority.parse("CUSTOMER_USER") != Authority.CUSTOMER_USER)
            throw new AssertionError("Existing role changed");
        System.out.println("PASS engineer role round trip and existing role lookup");
    }
}
