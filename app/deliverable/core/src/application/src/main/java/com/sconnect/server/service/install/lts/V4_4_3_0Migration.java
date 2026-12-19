// SPDX-FileCopyrightText: Copyright ThingsBoard, Inc.
// SPDX-License-Identifier: BUSL-1.1
package com.sconnect.server.service.install.lts;

import com.sconnect.server.queue.util.ScCoreComponent;
import org.springframework.stereotype.Component;

/**
 * Registers the Sprint 3 history evolution in the normal upgrade range from the merged 4.4.2 schema.
 * Existing two-bus rows remain unchanged; three-bus snapshots use the nullable loads_json column while the
 * database check keeps exactly one model input non-null. The DDL is idempotent for retry before version stamping.
 */
@Component
@ScCoreComponent
public class V4_4_3_0Migration implements Migration {

    @Override
    public String getVersion() {
        return "4.4.3.0";
    }
}
