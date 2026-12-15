package com.sconnect.server.dao.service.validator;

import com.sconnect.server.common.data.User;
import com.sconnect.server.common.data.id.CustomerId;
import com.sconnect.server.common.data.id.EntityId;
import com.sconnect.server.common.data.id.TenantId;
import com.sconnect.server.common.data.security.Authority;
import com.sconnect.server.dao.customer.CustomerDao;
import com.sconnect.server.dao.tenant.TenantService;
import com.sconnect.server.exception.DataValidationException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;

import java.util.UUID;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verifyNoInteractions;
import static org.mockito.Mockito.when;

class SimulationEngineerValidatorTest {
    private static final TenantId TENANT = TenantId.fromUUID(UUID.randomUUID());
    private static final TenantId OTHER_TENANT = TenantId.fromUUID(UUID.randomUUID());

    private final TenantService tenants = mock(TenantService.class);
    private final CustomerDao customers = mock(CustomerDao.class);
    private final TestValidator validator = new TestValidator();

    private static class TestValidator extends UserDataValidator {
        void check(TenantId requestTenant, User user) {
            validateDataImpl(requestTenant, user);
        }
    }

    @BeforeEach
    void setUp() {
        ReflectionTestUtils.setField(validator, "tenantService", tenants);
        ReflectionTestUtils.setField(validator, "customerDao", customers);
        when(tenants.tenantExists(TENANT)).thenReturn(true);
    }

    @Test
    void engineerMustBelongOnlyToTheCurrentTenant() {
        assertDoesNotThrow(() -> validator.check(TENANT, engineer(TENANT)));

        assertThrows(DataValidationException.class, () -> validator.check(TENANT, engineer(OTHER_TENANT)));
        assertThrows(DataValidationException.class, () -> validator.check(TENANT, engineer(TenantId.SYS_TENANT_ID)));

        var withoutTenant = engineer(null);
        assertThrows(DataValidationException.class, () -> validator.check(TENANT, withoutTenant));
        verifyNoInteractions(customers);
    }

    @Test
    void engineerCannotBeAssignedToACustomer() {
        var user = engineer(TENANT);
        user.setCustomerId(new CustomerId(UUID.randomUUID()));
        assertThrows(DataValidationException.class, () -> validator.check(TENANT, user));
        verifyNoInteractions(customers);
    }

    @Test
    void existingRoleValidationRemainsAvailable() {
        var tenantAdmin = user(Authority.TENANT_ADMIN, TENANT);
        tenantAdmin.setCustomerId(new CustomerId(EntityId.NULL_UUID));
        assertDoesNotThrow(() -> validator.check(TENANT, tenantAdmin));

        var sysAdmin = user(Authority.SYS_ADMIN, TenantId.SYS_TENANT_ID);
        sysAdmin.setCustomerId(new CustomerId(EntityId.NULL_UUID));
        assertDoesNotThrow(() -> validator.check(TENANT, sysAdmin));
    }

    private static User engineer(TenantId tenantId) {
        return user(Authority.SIMULATION_ENGINEER, tenantId);
    }

    private static User user(Authority authority, TenantId tenantId) {
        var user = new User();
        user.setEmail("role-check@example.invalid");
        user.setAuthority(authority);
        user.setTenantId(tenantId);
        return user;
    }
}
