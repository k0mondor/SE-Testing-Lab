"""Acceptance tests for the INT harness (authored before implementation, TDD red).

Target under test: ``harness/int_harness.py`` (standard library only):
an in-process synthetic reference stub, the semantic checks, the mutation
self-check and the real-mode entry point.

Run from ``harness/``::

    python3 -B -m unittest discover -s tests -v

The suite is offline and deterministic: the synthetic stub binds only to
127.0.0.1, the real-mode cases use missing configuration and a local
bound-but-not-listening port, and the same-millisecond ordering data uses
fixed timestamps/runIds.  No third-party package, wall-clock assertion or
external service is involved.
"""

from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import urllib.request
from pathlib import Path

HARNESS_DIR = Path(__file__).resolve().parents[1]
if str(HARNESS_DIR) not in sys.path:
    sys.path.insert(0, str(HARNESS_DIR))

import int_harness  # noqa: E402  (must exist once the implementation lands)

CASE_ID = "two-bus-20kv-v1"
UUID_PATTERN = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
)
ISO_UTC_PATTERN = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?Z$"
)

# Independent expectations from docs/simulation-contract-v2.md (G0 v2).
# factor -> (BUS-LOAD voltagePu, LINE-1 loadingPercent)
CONTRACT_TABLE = {
    0.5: (0.9995997494508316, 15.075318337797864),
    1.0: (0.9991989968543008, 30.16272930776694),
    1.25: (0.9989984318420351, 37.71098120136258),
    1.5: (0.9987977407815526, 45.262270281756926),
}

EXPECTED_CHECK_IDS = (
    "auth_anonymous_401",
    "auth_system_admin_403",
    "auth_tenant_admin_403",
    "auth_regular_user_403",
    "auth_engineer_allowed",
    "entry_invalid_multiplier_rejected",
    "entry_other_validation_rejected",
    "run_multiplier_1_25_values",
    "run_multiplier_1_0_values",
    "history_success_semantics",
    "history_failure_semantics",
    "history_uuid_detail_rules",
    "history_pagination_bounds",
    "history_pagination_invalid",
    "history_same_millisecond_order",
    "isolation_same_tenant_read",
    "isolation_same_tenant_list",
    "isolation_cross_tenant_read_equivalence",
    "isolation_cross_tenant_counts",
    "isolation_account_switch",
    "fault_slow_body_timeout",
    "fault_connection_refused",
    "fault_downstream_mapping",
    "fault_recovery_retry",
    "restart_persistence",
)

# Each named mutation must be killed by exactly this set of check IDs.
EXPECTED_MUTANT_HITS = {
    "allow_anonymous": ("auth_anonymous_401",),
    "allow_admin": ("auth_system_admin_403", "auth_tenant_admin_403"),
    "allow_regular_user": ("auth_regular_user_403",),
    "invalid_multiplier_persists": ("entry_invalid_multiplier_rejected",),
    "entry_rejection_calls_downstream": (
        "entry_invalid_multiplier_rejected",
        "entry_other_validation_rejected",
    ),
    "timeout_no_failure_history": ("fault_slow_body_timeout",),
    "connection_refused_maps_504": (
        "fault_connection_refused",
        "fault_recovery_retry",
    ),
    "same_tenant_read_allowed": ("isolation_same_tenant_read",),
    "same_tenant_list_leaks": ("isolation_same_tenant_list",),
    "cross_tenant_response_differs": ("isolation_cross_tenant_read_equivalence",),
    "cross_tenant_count_leaks": (
        "isolation_cross_tenant_counts",
        "isolation_account_switch",
    ),
    "pagination_out_of_range_returns_data": ("history_pagination_bounds",),
    "pagination_sort_reversed": ("history_same_millisecond_order",),
    "pagination_invalid_accepted": ("history_pagination_invalid",),
    "list_includes_result": ("history_success_semantics",),
    "failure_detail_includes_result": ("history_failure_semantics",),
    "uuid_format_not_400": ("history_uuid_detail_rules",),
    "downstream_500_mis_mapped": ("fault_downstream_mapping",),
    "recovery_retry_no_new_record": ("fault_recovery_retry",),
    "restart_loses_history": ("restart_persistence",),
    "multiplier_calculation_wrong": ("run_multiplier_1_25_values",),
    "default_multiplier_wrong": ("run_multiplier_1_0_values",),
}

REQUIRED_MUTATION_CATEGORIES = {
    "allow_anonymous",
    "allow_admin",
    "invalid_multiplier_persists",
    "timeout_no_failure_history",
    "connection_refused_maps_504",
    "same_tenant_read_allowed",
    "cross_tenant_response_differs",
    "pagination_out_of_range_returns_data",
    "pagination_sort_reversed",
    "list_includes_result",
    "failure_detail_includes_result",
    "recovery_retry_no_new_record",
    "restart_loses_history",
    "multiplier_calculation_wrong",
    "entry_rejection_calls_downstream",
}

REAL_ENV_KEYS = (
    "INT_BASE_URL",
    "INT_TOKEN_A",
    "INT_TOKEN_B",
    "INT_TOKEN_C",
    "INT_TOKEN_SYSTEM_ADMIN",
    "INT_TOKEN_TENANT_ADMIN",
    "INT_TOKEN_USER",
)

_UNSET = object()
_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def http_request(base_url, method, path, *, token=None, json_body=_UNSET,
                 raw_body=None, content_type="application/json"):
    """Call the loopback stub and return (status, parsed_json_or_text)."""
    url = base_url.rstrip("/") + path
    data = None
    headers = {}
    if json_body is not _UNSET:
        data = json.dumps(json_body, ensure_ascii=False).encode("utf-8")
        headers["Content-Type"] = content_type
    elif raw_body is not None:
        data = raw_body.encode("utf-8") if isinstance(raw_body, str) else raw_body
        headers["Content-Type"] = content_type
    if token is not None:
        headers["Authorization"] = "Bearer " + token
    request = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with _OPENER.open(request, timeout=15) as response:
            status = response.status
            raw = response.read()
    except urllib.error.HTTPError as exc:
        status = exc.code
        raw = exc.read()
    text = raw.decode("utf-8")
    try:
        payload = json.loads(text)
    except json.JSONDecodeError:
        payload = text
    return status, payload


class _Mixin:
    def assert_contract_values(self, payload, factor):
        """Compare a public success response with the independent table."""
        self.assertEqual(payload["caseId"], CASE_ID)
        self.assertEqual(payload["loadFactor"], factor)
        self.assertIs(payload["converged"], True)
        self.assertRegex(payload["runId"], UUID_PATTERN)

        # Strict public shape: no extra/internal fields may leak out.
        self.assertEqual(
            set(payload),
            {"runId", "caseId", "loadFactor", "converged", "buses", "lines"},
            "success response must carry exactly the contract keys",
        )
        voltage, loading = CONTRACT_TABLE[factor]

        buses = payload["buses"]
        self.assertEqual(len(buses), 2)
        for item in buses:
            self.assertEqual(set(item), {"id", "voltagePu"}, item)
        bus_map = {item["id"]: item for item in buses}
        self.assertEqual(len(bus_map), 2, "buses must not contain duplicates")
        self.assertEqual(set(bus_map), {"BUS-SLACK", "BUS-LOAD"})
        self.assertAlmostEqual(bus_map["BUS-SLACK"]["voltagePu"], 1.0, delta=1e-8)
        self.assertAlmostEqual(bus_map["BUS-LOAD"]["voltagePu"], voltage, delta=1e-8)

        lines = payload["lines"]
        self.assertEqual(len(lines), 1)
        for item in lines:
            self.assertEqual(set(item), {"id", "loadingPercent"}, item)
        line_map = {item["id"]: item for item in lines}
        self.assertEqual(set(line_map), {"LINE-1"})
        self.assertAlmostEqual(
            line_map["LINE-1"]["loadingPercent"], loading, delta=1e-5
        )

    def assert_not_found(self, status, payload):
        self.assertEqual(status, 404)
        self.assertEqual(payload["error"]["code"], "HISTORY_NOT_FOUND")
        self.assertEqual(payload["error"]["message"], "历史记录不存在")

    @staticmethod
    def not_found_signature(status, payload):
        return status, payload["error"]["code"], payload["error"]["message"]


class ReferenceStubAccessTest(_Mixin, unittest.TestCase):
    """The synthetic reference stub rejects bad callers/inputs with no side effects."""

    def setUp(self):
        self.env = int_harness.SyntheticEnvironment()
        self.env.start()
        self.addCleanup(self.env.close)

    def call(self, method, path, *, role=None, token=None, json_body=_UNSET,
             raw_body=None, content_type="application/json"):
        if token is None and role is not None:
            token = self.env.tokens[role]
        return http_request(
            self.env.base_url,
            method,
            path,
            token=token,
            json_body=json_body,
            raw_body=raw_body,
            content_type=content_type,
        )

    def test_auth_entry_and_malformed_id_rejections_leave_no_trace(self):
        valid = {"caseId": CASE_ID, "loadFactor": 1.0}
        missing = "00000000-0000-4000-8000-000000000000"

        # Anonymous (missing or invalid credentials) -> 401 on all three APIs.
        status, _ = self.call("POST", "/api/simulation/run", json_body=valid)
        self.assertEqual(status, 401)
        status, _ = self.call("GET", "/api/simulation/history")
        self.assertEqual(status, 401)
        status, _ = self.call("GET", "/api/simulation/history/" + missing)
        self.assertEqual(status, 401)
        status, _ = self.call(
            "POST", "/api/simulation/run", token="expired-or-unknown-token",
            json_body=valid,
        )
        self.assertEqual(status, 401)

        # Non-engineer roles -> 403 on all three APIs.
        for role in ("system_admin", "tenant_admin", "user"):
            status, _ = self.call("POST", "/api/simulation/run", role=role, json_body=valid)
            self.assertEqual(status, 403, role)
            status, _ = self.call("GET", "/api/simulation/history", role=role)
            self.assertEqual(status, 403, role)
            status, _ = self.call(
                "GET", "/api/simulation/history/" + missing, role=role
            )
            self.assertEqual(status, 403, role)

        # Entry validation rejections -> no history row and no downstream call.
        status, body = self.call(
            "POST", "/api/simulation/run", role="A",
            json_body={"caseId": CASE_ID, "loadFactor": 1.6},
        )
        self.assertEqual(status, 400)
        self.assertEqual(body["error"]["code"], "INVALID_INPUT")

        status, body = self.call(
            "POST", "/api/simulation/run", role="A",
            json_body={"caseId": "unknown-case"},
        )
        self.assertEqual(status, 404)
        self.assertEqual(body["error"]["code"], "UNKNOWN_CASE")

        status, body = self.call(
            "GET", "/api/simulation/history/not-a-uuid", role="A"
        )
        self.assertEqual(status, 400)
        self.assertEqual(body["error"]["code"], "INVALID_INPUT")

        status, body = self.call(
            "GET", "/api/simulation/history/" + missing, role="A"
        )
        self.assert_not_found(status, body)

        status, listing = self.call("GET", "/api/simulation/history", role="A")
        self.assertEqual(status, 200)
        self.assertEqual(listing["data"], [])
        self.assertEqual(listing["totalElements"], 0)
        self.assertEqual(listing["totalPages"], 0)
        self.assertIs(listing["hasNext"], False)
        self.assertEqual(self.env.downstream_calls, 0)


class ReferenceStubHistoryTest(_Mixin, unittest.TestCase):
    """The synthetic reference stub emits contract-exact history projections."""

    def setUp(self):
        self.env = int_harness.SyntheticEnvironment()
        self.env.start()
        self.addCleanup(self.env.close)

    def call(self, method, path, *, role="A", json_body=_UNSET):
        return http_request(
            self.env.base_url,
            method,
            path,
            token=self.env.tokens[role],
            json_body=json_body,
        )

    def test_success_values_history_projection_and_404_equivalence(self):
        status, run = self.call(
            "POST", "/api/simulation/run",
            json_body={"caseId": CASE_ID, "loadFactor": 1.25},
        )
        self.assertEqual(status, 200)
        self.assert_contract_values(run, 1.25)

        # List: summary only, no result/ownership/errorCode on success.
        status, listing = self.call("GET", "/api/simulation/history")
        self.assertEqual(status, 200)
        self.assertEqual(listing["totalElements"], 1)
        self.assertEqual(listing["totalPages"], 1)
        self.assertIs(listing["hasNext"], False)
        self.assertEqual(len(listing["data"]), 1)
        item = listing["data"][0]
        self.assertEqual(
            set(item),
            {"runId", "caseId", "loadFactor", "createdAt", "status"},
        )
        self.assertEqual(item["runId"], run["runId"])
        self.assertEqual(item["caseId"], CASE_ID)
        self.assertEqual(item["loadFactor"], 1.25)
        self.assertEqual(item["status"], "SUCCESS")
        self.assertRegex(item["createdAt"], ISO_UTC_PATTERN)
        self.assertNotIn("result", item)
        self.assertNotIn("errorCode", item)

        # Detail: summary + result, outer/inner runId equal, no errorCode.
        status, detail = self.call(
            "GET", "/api/simulation/history/" + run["runId"]
        )
        self.assertEqual(status, 200)
        self.assertEqual(
            set(detail),
            {"runId", "caseId", "loadFactor", "createdAt", "status", "result"},
        )
        self.assertEqual(detail["runId"], run["runId"])
        self.assertEqual(detail["status"], "SUCCESS")
        self.assertEqual(detail["createdAt"], item["createdAt"])
        self.assertEqual(detail["result"], run)
        self.assertEqual(detail["result"]["runId"], detail["runId"])
        self.assertNotIn("errorCode", detail)

        # Contract section 4: UUID path lookup is case-insensitive; the
        # uppercase form returns the same 200 payload as the canonical one.
        status, upper_detail = self.call(
            "GET", "/api/simulation/history/" + run["runId"].upper()
        )
        self.assertEqual(status, 200)
        self.assertEqual(upper_detail, detail)

        for field in ("tenantId", "userId", "owner", "ownerId", "tenant", "user"):
            self.assertNotIn(field, item)
            self.assertNotIn(field, detail)

        # Other identities see nothing in their lists.
        for role in ("B", "C"):
            status, other = self.call("GET", "/api/simulation/history", role=role)
            self.assertEqual(status, 200, role)
            self.assertEqual(other["data"], [], role)
            self.assertEqual(other["totalElements"], 0, role)
            self.assertEqual(other["totalPages"], 0, role)
            self.assertIs(other["hasNext"], False, role)

        # Same-tenant B and cross-tenant C get the same 404 as a missing ID.
        missing = "00000000-0000-4000-8000-000000000000"
        signatures = []
        for role in ("A", "B", "C"):
            status, body = self.call(
                "GET", "/api/simulation/history/" + missing, role=role
            )
            self.assert_not_found(status, body)
            signatures.append(self.not_found_signature(status, body))
        for role in ("B", "C"):
            status, body = self.call(
                "GET", "/api/simulation/history/" + run["runId"], role=role
            )
            self.assert_not_found(status, body)
            signatures.append(self.not_found_signature(status, body))
        self.assertEqual(len(set(signatures)), 1, "404 responses must be equivalent")


class ReferenceStubFaultTest(_Mixin, unittest.TestCase):
    """The synthetic reference stub persists failures, recovers and survives restarts."""

    def setUp(self):
        self.env = int_harness.SyntheticEnvironment()
        self.env.start()
        self.addCleanup(self.env.close)

    def call(self, method, path, *, role="A", json_body=_UNSET, token=_UNSET):
        actual_token = self.env.tokens[role] if token is _UNSET else token
        return http_request(
            self.env.base_url,
            method,
            path,
            token=actual_token,
            json_body=json_body,
        )

    def list_history(self):
        status, listing = self.call("GET", "/api/simulation/history?page=0&pageSize=100")
        self.assertEqual(status, 200)
        return listing

    @staticmethod
    def failures(listing):
        return [item for item in listing["data"] if item["status"] != "SUCCESS"]

    def test_refusal_timeout_mapping_recovery_and_restart_persistence(self):
        run_body = {"caseId": CASE_ID, "loadFactor": 1.0}
        status, first = self.call("POST", "/api/simulation/run", json_body=run_body)
        self.assertEqual(status, 200)
        self.assert_contract_values(first, 1.0)

        # Downstream stopped: connection refused -> 503 + one failure row,
        # while the old success stays readable.
        self.env.stop_downstream()
        status, body = self.call("POST", "/api/simulation/run", json_body=run_body)
        self.assertEqual(status, 503)
        self.assertEqual(body["error"]["code"], "SIMULATION_UNAVAILABLE")
        listing = self.list_history()
        self.assertEqual(listing["totalElements"], 2)
        failed = self.failures(listing)
        self.assertEqual(len(failed), 1)
        self.assertEqual(
            set(failed[0]),
            {"runId", "caseId", "loadFactor", "createdAt", "status", "errorCode"},
        )
        self.assertEqual(failed[0]["status"], "SIMULATION_UNAVAILABLE")
        self.assertEqual(failed[0]["errorCode"], failed[0]["status"])
        self.assertNotIn("result", failed[0])
        status, detail = self.call(
            "GET", "/api/simulation/history/" + first["runId"]
        )
        self.assertEqual(status, 200)
        self.assertEqual(detail["runId"], first["runId"])

        # Recovered: retry succeeds with a new runId and the failure stays.
        self.env.start_downstream()
        status, retried = self.call("POST", "/api/simulation/run", json_body=run_body)
        self.assertEqual(status, 200)
        self.assert_contract_values(retried, 1.0)
        self.assertNotEqual(retried["runId"], first["runId"])
        self.assertEqual(self.list_history()["totalElements"], 3)

        # Slow body beyond the (synthetic-scaled) total limit -> 504, one row,
        # exactly one downstream request (no automatic retry).
        self.env.set_downstream_mode("slow_body")
        status, body = self.call("POST", "/api/simulation/run", json_body=run_body)
        self.assertEqual(status, 504)
        self.assertEqual(body["error"]["code"], "SIMULATION_TIMEOUT")
        self.assertEqual(self.env.downstream_calls, 3)
        listing = self.list_history()
        self.assertEqual(listing["totalElements"], 4)
        timeouts = [item for item in self.failures(listing)
                    if item["status"] == "SIMULATION_TIMEOUT"]
        self.assertEqual(len(timeouts), 1)
        self.assertEqual(timeouts[0]["errorCode"], "SIMULATION_TIMEOUT")

        # Controlled downstream 422 maps to NOT_CONVERGED and is persisted.
        self.env.set_downstream_mode("error_422")
        status, body = self.call("POST", "/api/simulation/run", json_body=run_body)
        self.assertEqual(status, 422)
        self.assertEqual(body["error"]["code"], "NOT_CONVERGED")
        listing = self.list_history()
        self.assertEqual(listing["totalElements"], 5)
        unconverged = [item for item in self.failures(listing)
                       if item["status"] == "NOT_CONVERGED"]
        self.assertEqual(len(unconverged), 1)
        self.assertEqual(unconverged[0]["errorCode"], "NOT_CONVERGED")

        # Restart keeps history and the stored result readable.
        before = {item["runId"] for item in listing["data"]}
        self.env.restart_sut()
        after_listing = self.list_history()
        self.assertEqual(after_listing["totalElements"], 5)
        self.assertEqual({item["runId"] for item in after_listing["data"]}, before)
        status, detail = self.call(
            "GET", "/api/simulation/history/" + first["runId"]
        )
        self.assertEqual(status, 200)
        self.assertEqual(detail["status"], "SUCCESS")
        self.assertEqual(detail["result"]["runId"], first["runId"])


class SyntheticSelfcheckTest(_Mixin, unittest.TestCase):
    """The synthetic self-check is labelled, stable and kills every named mutation."""

    @classmethod
    def setUpClass(cls):
        cls.report = int_harness.run_selfcheck()

    def test_report_is_json_and_every_result_is_labelled_synthetic(self):
        report = self.report
        json.dumps(report, ensure_ascii=False)  # must be structured/serialisable
        self.assertEqual(report["mode"], "synthetic_selfcheck")
        self.assertEqual(report["label"], "synthetic_selfcheck")
        self.assertIs(report["counts_as_real"], False)
        self.assertIs(report["all_passed"], True)

        reference = report["reference"]
        self.assertEqual(reference["label"], "synthetic_selfcheck")
        self.assertIs(reference["counts_as_real"], False)

        mutants = report["mutants"]
        self.assertEqual(len(mutants), len(EXPECTED_MUTANT_HITS))
        for mutant in mutants:
            self.assertEqual(mutant["label"], "synthetic_selfcheck", mutant["name"])
            self.assertIs(mutant["counts_as_real"], False, mutant["name"])
        self.assertEqual(
            {check["status"] for check in reference["checks"]}, {"通过"}
        )

    def test_reference_passes_all_stable_checks(self):
        self.assertEqual(tuple(int_harness.CHECK_IDS), EXPECTED_CHECK_IDS)
        self.assertEqual(len(set(int_harness.CHECK_IDS)), len(EXPECTED_CHECK_IDS))

        reference = self.report["reference"]
        self.assertIs(reference["passed"], True)
        self.assertEqual(reference["total"], len(EXPECTED_CHECK_IDS))
        self.assertEqual(reference["passed_count"], len(EXPECTED_CHECK_IDS))
        self.assertEqual(reference["failed_ids"], [])
        self.assertEqual(
            [check["id"] for check in reference["checks"]],
            list(EXPECTED_CHECK_IDS),
        )
        for check in reference["checks"]:
            self.assertEqual(check["status"], "通过", check["id"])
            self.assertIsInstance(check["detail"], str, check["id"])

    def test_selfcheck_does_not_scale_real_mode_timeouts(self):
        # Contract section 3: 2 s connect cap, 5 s total cap.  The synthetic
        # self-check may scale its own timings but must not move these defaults.
        self.assertEqual(int_harness.REAL_TOTAL_TIMEOUT, 5.0)
        self.assertEqual(int_harness.REAL_CONNECT_TIMEOUT, 2.0)

    def test_every_named_mutation_is_killed_by_expected_check_ids(self):
        self.assertEqual(
            tuple(int_harness.MUTATION_NAMES), tuple(EXPECTED_MUTANT_HITS)
        )
        self.assertGreaterEqual(len(EXPECTED_MUTANT_HITS), 10)
        self.assertTrue(
            REQUIRED_MUTATION_CATEGORIES <= set(EXPECTED_MUTANT_HITS),
            "all required mutation categories must be named",
        )

        report = self.report
        mutants = report["mutants"]
        self.assertEqual([m["name"] for m in mutants], list(EXPECTED_MUTANT_HITS))
        self.assertEqual(report["mutants_total"], len(EXPECTED_MUTANT_HITS))
        self.assertEqual(report["mutants_killed"], len(EXPECTED_MUTANT_HITS))
        self.assertIs(report["all_passed"], True)

        for mutant in mutants:
            name = mutant["name"]
            expected = set(EXPECTED_MUTANT_HITS[name])
            self.assertIs(mutant["killed"], True, name)
            self.assertEqual(set(mutant["hit_ids"]), expected, name)
            self.assertEqual(set(mutant["expected_hit_ids"]), expected, name)
            self.assertEqual(mutant["missed_expected_ids"], [], name)
            self.assertEqual(mutant["unexpected_hit_ids"], [], name)
            self.assertEqual(len(mutant["hit_ids"]), len(set(mutant["hit_ids"])), name)
            self.assertIsInstance(mutant["description"], str, name)
            self.assertTrue(mutant["description"].strip(), name)


class RealModeBlockingTest(_Mixin, unittest.TestCase):
    """Real mode never turns missing config, a dead target or synthetic runs into passes."""

    SCRIPT = HARNESS_DIR / "int_harness.py"

    def clean_env(self):
        return {key: value for key, value in os.environ.items()
                if not key.startswith("INT_")}

    def run_real(self, env):
        with tempfile.TemporaryDirectory() as tmp:
            result_path = Path(tmp) / "real-result.json"
            completed = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(self.SCRIPT),
                    "--real",
                    "--result-file",
                    str(result_path),
                ],
                cwd=str(HARNESS_DIR),
                env=env,
                capture_output=True,
                text=True,
                timeout=60,
            )
            self.assertNotEqual(
                completed.returncode, 0,
                "blocked real run must exit non-zero; stdout=%r stderr=%r"
                % (completed.stdout[-500:], completed.stderr[-500:]),
            )
            self.assertTrue(
                result_path.is_file(),
                "real mode must always write the structured result file",
            )
            result = json.loads(result_path.read_text(encoding="utf-8"))
        self.assert_real_result_is_blocked(result)
        return result

    def assert_real_result_is_blocked(self, result):
        self.assertEqual(result["mode"], "real")
        self.assertEqual(result["label"], "real")
        self.assertIs(result["counts_as_real"], True)
        self.assertIs(result["synthetic_selfcheck_counted"], False)
        self.assertTrue(result["blocked_reason"].strip())

        checks = result["checks"]
        self.assertEqual(len(checks), len(EXPECTED_CHECK_IDS))
        self.assertEqual({c["id"] for c in checks}, set(EXPECTED_CHECK_IDS))
        for check in checks:
            self.assertEqual(check["status"], "阻塞", check["id"])
            self.assertIsInstance(check["detail"], str, check["id"])
            self.assertTrue(check["detail"].strip(), check["id"])

        self.assertEqual(
            result["summary"],
            {
                "total": len(EXPECTED_CHECK_IDS),
                "通过": 0,
                "失败": 0,
                "阻塞": len(EXPECTED_CHECK_IDS),
            },
        )

    def test_real_mode_timeout_defaults_match_contract(self):
        # Stable module constants for real mode: 5.0 s total, 2.0 s connect.
        self.assertEqual(int_harness.REAL_TOTAL_TIMEOUT, 5.0)
        self.assertEqual(int_harness.REAL_CONNECT_TIMEOUT, 2.0)

    def test_missing_configuration_blocks_all_items_with_zero_passes(self):
        self.run_real(self.clean_env())

    def test_unreachable_local_target_blocks_all_items_with_zero_passes(self):
        # Bind but never listen: the port refuses connections deterministically.
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        try:
            env = self.clean_env()
            env.update(
                {
                    "INT_BASE_URL": "http://127.0.0.1:%d" % port,
                    "INT_TOKEN_A": "dummy-token-a",
                    "INT_TOKEN_B": "dummy-token-b",
                    "INT_TOKEN_C": "dummy-token-c",
                    "INT_TOKEN_SYSTEM_ADMIN": "dummy-token-sysadmin",
                    "INT_TOKEN_TENANT_ADMIN": "dummy-token-tenantadmin",
                    "INT_TOKEN_USER": "dummy-token-user",
                }
            )
            self.run_real(env)
        finally:
            sock.close()


if __name__ == "__main__":
    unittest.main()
