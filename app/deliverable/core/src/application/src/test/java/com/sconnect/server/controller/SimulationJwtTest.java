package com.sconnect.server.controller;

import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.id.UserId;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.common.data.security.model.JwtSettings;
import com.sconnect.server.service.security.auth.jwt.settings.JwtSettingsService;
import com.sconnect.server.service.security.model.SecurityUser;
import com.sconnect.server.service.security.model.UserPrincipal;
import com.sconnect.server.service.security.model.token.JwtTokenFactory;
import com.sconnect.server.service.security.permission.UserPermissionsService;
import org.junit.jupiter.api.Test;
import org.springframework.security.core.AuthenticationException;
import java.security.SecureRandom;
import java.util.Base64;
import java.util.UUID;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class SimulationJwtTest {
    private JwtTokenFactory factory() {
        byte[] key = new byte[64];
        new SecureRandom().nextBytes(key);
        var settings = mock(JwtSettingsService.class);
        when(settings.getJwtSettings()).thenReturn(new JwtSettings(120, 600, "course-test", Base64.getEncoder().encodeToString(key)));
        return new JwtTokenFactory(settings, mock(UserPermissionsService.class));
    }

    @Test
    void signedTokensPreserveIdentityTenantAndRole() {
        var factory = factory();
        for (var role : new Authority[]{Authority.SIMULATION_ENGINEER, Authority.TENANT_ADMIN, Authority.CUSTOMER_USER, Authority.SYS_ADMIN}) {
            var user = new SecurityUser(new UserId(UUID.randomUUID()));
            user.setEmail("qa@example.invalid");
            user.setUserPrincipal(new UserPrincipal(UserPrincipal.Type.USER_NAME, user.getEmail()));
            user.setTenantId(role == Authority.SYS_ADMIN ? TenantId.SYS_TENANT_ID : TenantId.fromUUID(UUID.randomUUID()));
            user.setAuthority(role);
            user.setEnabled(true);
            String token = factory.createAccessJwtToken(user).token();
            var decoded = factory.parseAccessJwtToken(token);
            assertEquals(user.getId(), decoded.getId());
            assertEquals(user.getTenantId(), decoded.getTenantId());
            assertEquals(role, decoded.getAuthority());
            assertEquals(role.name(), decoded.getAuthorities().iterator().next().getAuthority());
            assertThrows(AuthenticationException.class, () -> factory().parseAccessJwtToken(token));
        }
    }
}
