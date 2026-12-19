--
-- SPDX-FileCopyrightText: Copyright The ThingsBoard Authors
-- SPDX-FileCopyrightText: Modifications Copyright ThingsBoard, Inc.
-- SPDX-License-Identifier: Apache-2.0 AND BUSL-1.1
--

-- Sprint 3: retain two-bus factor snapshots and add immutable three-bus load snapshots.
-- Safe to rerun if a patch fails before its schema version is recorded.
ALTER TABLE simulation_history ADD COLUMN IF NOT EXISTS loads_json VARCHAR(512);
ALTER TABLE simulation_history ALTER COLUMN load_factor DROP NOT NULL;
ALTER TABLE simulation_history DROP CONSTRAINT IF EXISTS simulation_history_load_factor_check;
ALTER TABLE simulation_history DROP CONSTRAINT IF EXISTS simulation_history_case_input_check;
ALTER TABLE simulation_history ADD CONSTRAINT simulation_history_case_input_check CHECK (
    (case_id = 'two-bus-20kv-v1' AND load_factor IS NOT NULL AND load_factor >= 0.5 AND load_factor <= 1.5
     AND loads_json IS NULL) OR
    (case_id = 'three-bus-20kv-v1' AND load_factor IS NULL AND loads_json IS NOT NULL
     AND octet_length(loads_json) <= 512)
);
