package com.sconnect.server.controller;

import com.sconnect.rule.engine.api.MailService;
import com.sconnect.server.common.data.User;
import com.sconnect.server.common.data.exception.SconnectErrorCode;
import com.sconnect.server.common.data.exception.SconnectException;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.dao.entity.EntityService;
import com.sconnect.server.service.entitiy.user.ScUserService;
import com.sconnect.server.service.query.EntityQueryService;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.security.model.token.JwtTokenFactory;
import com.sconnect.server.service.security.permission.UserPermissionsService;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.security.authentication.TestingAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.mock;

class UserRoleAssignmentTest {
    private static final TenantId TENANT = TenantId.fromUUID(UUID.randomUUID());

    private final UserController controller = new UserController(
            mock(MailService.class),
            mock(UserPermissionsService.class),
            mock(JwtTokenFactory.class),
            mock(ApplicationEventPublisher.class),
            mock(ScUserService.class),
            mock(EntityQueryService.class),
            mock(EntityService.class));

    @AfterEach
    void clearSecurityContext() {
        SecurityContextHolder.clearContext();
    }

    @Test
    void ordinaryUsersAndSystemAdministratorsCannotAssignEngineerRole() {
        for (Authority caller : new Authority[]{Authority.CUSTOMER_USER, Authority.SYS_ADMIN}) {
            authenticate(caller, TENANT);
            assertDenied(engineer(TENANT));
        }
    }

    @Test
    void tenantAdministratorCannotAssignEngineerToAnotherTenant() {
        authenticate(Authority.TENANT_ADMIN, TENANT);
        assertDenied(engineer(TenantId.fromUUID(UUID.randomUUID())));
    }

    private void authenticate(Authority authority, TenantId tenantId) {
        var principal = new SecurityUser(new UserId(UUID.randomUUID()));
        principal.setAuthority(authority);
        principal.setTenantId(tenantId);
        SecurityContextHolder.getContext().setAuthentication(
                new TestingAuthenticationToken(principal, null, authority.name()));
    }

    private void assertDenied(User user) {
        var error = assertThrows(SconnectException.class,
                () -> controller.saveUser(user, false, null, null, null));
        assertEquals(SconnectErrorCode.PERMISSION_DENIED, error.getErrorCode());
    }

    private static User engineer(TenantId tenantId) {
        var user = new User();
        user.setEmail("engineer@example.invalid");
        user.setAuthority(Authority.SIMULATION_ENGINEER);
        user.setTenantId(tenantId);
        return user;
    }
}
