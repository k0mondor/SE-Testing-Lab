#!/usr/bin/env python3
"""Independent Sprint 2 system checks for the simulation run/history contract.

The script deliberately uses only the standard library.  It does not create test
accounts, print tokens, or infer a successful result from an HTTP status alone.
Prepare isolated accounts with the project's provisioning procedure first, then
provide the engineer token through the environment:

  SIM_CORE_URL=http://127.0.0.1:28280 \
  SIM_ENGINEER_TOKEN='...' \
  python3 -B tests/e2e/verify_t2_contract.py

Set SIM_ENGINEER_TOKEN_B and SIM_ENGINEER_TOKEN_C to add same-tenant and
cross-tenant visibility checks.  Tokens are read only from the environment and
are never written to evidence.
"""

from __future__ import annotations

import argparse
import json
import math
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from app.deliverable.productservices.simulation.reference import (
    LOADING_TOLERANCE_PP,
    VOLTAGE_TOLERANCE_PU,
    reference_values,
)


@dataclass
class Response:
    status: int
    body: Any
    raw: bytes


def request(base_url: str, token: str, method: str, path: str, payload: Any = None) -> Response:
    data = None if payload is None else json.dumps(payload, separators=(",", ":"), allow_nan=False).encode()
    headers = {"Accept": "application/json", "Authorization": f"Bearer {token}"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(base_url.rstrip("/") + path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            raw = response.read()
            status = response.status
    except urllib.error.HTTPError as error:
        raw = error.read()
        status = error.code
    try:
        body = json.loads(raw)
    except json.JSONDecodeError as error:
        raise AssertionError(f"{method} {path} returned non-JSON body: {raw[:160]!r}") from error
    return Response(status, body, raw)


def assert_error(response: Response, status: int, code: str) -> None:
    assert response.status == status, (response.status, response.body)
    assert isinstance(response.body, dict) and set(response.body) == {"error"}, response.body
    assert response.body["error"]["code"] == code, response.body


def assert_result(response: Response, factor: float) -> str:
    assert response.status == 200, (response.status, response.body)
    body = response.body
    assert isinstance(body, dict)
    assert isinstance(body.get("runId"), str) and len(body["runId"]) == 36, body
    assert body["caseId"] == "two-bus-20kv-v1", body
    assert body["loadFactor"] == factor, body
    assert body["converged"] is True, body
    expected = reference_values(factor)
    assert [item["id"] for item in body["buses"]] == ["BUS-SLACK", "BUS-LOAD"], body
    assert [item["id"] for item in body["lines"]] == ["LINE-1"], body
    for item in body["buses"]:
        assert math.isfinite(item["voltagePu"])
        assert abs(item["voltagePu"] - expected["buses"][item["id"]]) <= VOLTAGE_TOLERANCE_PU, body
    for item in body["lines"]:
        assert math.isfinite(item["loadingPercent"])
        assert abs(item["loadingPercent"] - expected["lines"][item["id"]]) <= LOADING_TOLERANCE_PP, body
    return body["runId"]


def run_checks(base_url: str, token: str, token_b: str | None, token_c: str | None) -> int:
    print("T2 independent contract checks")

    default_id = assert_result(request(base_url, token, "POST", "/api/simulation/run", {"caseId": "two-bus-20kv-v1"}), 1.0)
    explicit = request(base_url, token, "POST", "/api/simulation/run", {"caseId": "two-bus-20kv-v1", "loadFactor": 1.0})
    explicit_id = assert_result(explicit, 1.0)
    assert explicit_id != default_id
    for factor in (0.5, 1.25, 1.5):
        assert_result(request(base_url, token, "POST", "/api/simulation/run", {"caseId": "two-bus-20kv-v1", "loadFactor": factor}), factor)

    invalid = (
        {"caseId": "two-bus-20kv-v1", "loadFactor": 0.49999},
        {"caseId": "two-bus-20kv-v1", "loadFactor": 1.50001},
        {"caseId": "two-bus-20kv-v1", "loadFactor": None},
        {"caseId": "two-bus-20kv-v1", "loadFactor": True},
        {"caseId": "two-bus-20kv-v1", "loadFactor": "1"},
        {"caseId": "two-bus-20kv-v1", "loadFactor": []},
        {"caseId": "two-bus-20kv-v1", "loadFactor": {}},
        {"caseId": "two-bus-20kv-v1", "tenantId": "forged"},
    )
    for payload in invalid:
        assert_error(request(base_url, token, "POST", "/api/simulation/run", payload), 400, "INVALID_INPUT")

    history = request(base_url, token, "GET", "/api/simulation/history?page=0&pageSize=20")
    assert history.status == 200 and isinstance(history.body, dict), history.body
    assert set(history.body) == {"data", "totalElements", "totalPages", "hasNext"}, history.body
    assert all("result" not in item for item in history.body["data"]), history.body
    detail = request(base_url, token, "GET", f"/api/simulation/history/{default_id}")
    assert detail.status == 200 and detail.body["runId"] == default_id, detail.body
    assert detail.body["result"]["runId"] == default_id, detail.body
    assert_error(request(base_url, token, "GET", "/api/simulation/history?page=-1"), 400, "INVALID_INPUT")
    assert_error(request(base_url, token, "GET", "/api/simulation/history?page=0&pageSize=101"), 400, "INVALID_INPUT")
    assert_error(request(base_url, token, "GET", "/api/simulation/history/not-a-uuid"), 400, "INVALID_INPUT")

    if token_b and token_c:
        for name, other_token in (("same-tenant", token_b), ("cross-tenant", token_c)):
            other_list = request(base_url, other_token, "GET", "/api/simulation/history?page=0&pageSize=100")
            assert other_list.status == 200, (name, other_list.body)
            assert default_id not in {item["runId"] for item in other_list.body["data"]}, (name, other_list.body)
            hidden = request(base_url, other_token, "GET", f"/api/simulation/history/{default_id}")
            assert_error(hidden, 404, "HISTORY_NOT_FOUND")
        print("visibility checks: same-tenant and cross-tenant passed")
    else:
        print("visibility checks: skipped (set SIM_ENGINEER_TOKEN_B and SIM_ENGINEER_TOKEN_C)")

    print("run/factor/input/history checks: passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default=os.environ.get("SIM_CORE_URL", "http://127.0.0.1:28280"))
    args = parser.parse_args()
    token = os.environ.get("SIM_ENGINEER_TOKEN")
    if not token:
        parser.error("SIM_ENGINEER_TOKEN is required; do not put a token in the command or repository files")
    return run_checks(args.base_url, token, os.environ.get("SIM_ENGINEER_TOKEN_B"), os.environ.get("SIM_ENGINEER_TOKEN_C"))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (AssertionError, urllib.error.URLError) as error:
        print(f"T2 check failed: {error}", file=sys.stderr)
        raise SystemExit(1)
