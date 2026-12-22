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
from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime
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


def assert_history_page(response: Response, *, page_size: int) -> dict[str, Any]:
    assert response.status == 200 and isinstance(response.body, dict), response.body
    assert set(response.body) == {"data", "totalElements", "totalPages", "hasNext"}, response.body
    assert isinstance(response.body["data"], list)
    assert len(response.body["data"]) <= page_size, response.body
    assert all("result" not in item for item in response.body["data"]), response.body
    return response.body


def assert_history_order(data: list[dict[str, Any]]) -> None:
    # Whole-second timestamps omit the fraction, so lexical order can invert time.
    keys = []
    for item in data:
        stamp = item["createdAt"]
        assert isinstance(stamp, str) and stamp.endswith("Z"), stamp
        instant = datetime.fromisoformat(stamp[:-1] + "+00:00")
        keys.append((instant, item["runId"]))
    assert keys == sorted(keys, reverse=True), keys


def check_stable_pages(base_url: str, token: str, total: int) -> list[dict[str, Any]]:
    """Scan a dedicated account with no concurrent writes during pagination."""
    size = 100
    pages = math.ceil(total / size)
    rows = []
    for index in range(pages):
        page = assert_history_page(
            request(base_url, token, "GET", f"/api/simulation/history?page={index}&pageSize={size}"),
            page_size=size,
        )
        assert page["totalElements"] == total, "history changed during scan"
        assert page["totalPages"] == pages and page["hasNext"] == (index + 1 < pages)
        assert len(page["data"]) == min(size, total - index * size), index
        rows.extend(page["data"])
    assert len({row["runId"] for row in rows}) == total, "duplicate history ID"
    assert_history_order(rows)
    print(f"history scan: {total} unique records on {pages} pages")
    return rows


def run_checks(base_url: str, token: str, token_b: str | None, token_c: str | None) -> int:
    print("T2 independent contract checks")

    default_id = assert_result(request(base_url, token, "POST", "/api/simulation/run", {"caseId": "two-bus-20kv-v1"}), 1.0)
    explicit = request(base_url, token, "POST", "/api/simulation/run", {"caseId": "two-bus-20kv-v1", "loadFactor": 1.0})
    explicit_id = assert_result(explicit, 1.0)
    assert explicit_id != default_id
    for factor in (0.5, 1.25, 1.5):
        assert_result(request(base_url, token, "POST", "/api/simulation/run", {"caseId": "two-bus-20kv-v1", "loadFactor": factor}), factor)

    # Alternate factors and repeat the same input.  This catches a solver or
    # Core implementation that mutates shared state or merely scales an old
    # response instead of creating a fresh model per request.
    alternating_ids = []
    for factor in (0.5, 1.5, 0.75, 1.25, 0.5, 1.5):
        alternating_ids.append(
            assert_result(
                request(
                    base_url,
                    token,
                    "POST",
                    "/api/simulation/run",
                    {"caseId": "two-bus-20kv-v1", "loadFactor": factor},
                ),
                factor,
            )
        )
    assert len(set(alternating_ids)) == len(alternating_ids), alternating_ids

    # Concurrent calls must each receive a fresh, numerically correct result.
    def concurrent_run(factor: float) -> str:
        return assert_result(
            request(
                base_url,
                token,
                "POST",
                "/api/simulation/run",
                {"caseId": "two-bus-20kv-v1", "loadFactor": factor},
            ),
            factor,
        )

    with ThreadPoolExecutor(max_workers=4) as executor:
        concurrent_ids = list(executor.map(concurrent_run, (0.5, 1.0, 1.25, 1.5)))
    assert len(set(concurrent_ids)) == len(concurrent_ids), concurrent_ids

    before_invalid = request(base_url, token, "GET", "/api/simulation/history?page=0&pageSize=100")
    before_invalid_page = assert_history_page(before_invalid, page_size=100)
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
    after_invalid_page = assert_history_page(
        request(base_url, token, "GET", "/api/simulation/history?page=0&pageSize=100"),
        page_size=100,
    )
    assert after_invalid_page["totalElements"] == before_invalid_page["totalElements"], (
        before_invalid_page,
        after_invalid_page,
    )
    assert [item["runId"] for item in after_invalid_page["data"]] == [
        item["runId"] for item in before_invalid_page["data"]
    ]

    history = request(base_url, token, "GET", "/api/simulation/history?page=0&pageSize=20")
    history_page = assert_history_page(history, page_size=20)
    assert_history_order(history_page["data"])
    page_size_one = assert_history_page(
        request(base_url, token, "GET", "/api/simulation/history?page=0&pageSize=1"),
        page_size=1,
    )
    rows = check_stable_pages(base_url, token, history_page["totalElements"])
    assert history_page["data"] == rows[:20]
    assert page_size_one["data"] == rows[:1]
    assert page_size_one["totalElements"] == len(rows)
    last_page = max(page_size_one["totalPages"] - 1, 0)
    last_page_body = assert_history_page(
        request(base_url, token, "GET", f"/api/simulation/history?page={last_page}&pageSize=1"),
        page_size=1,
    )
    assert last_page_body["data"] == rows[-1:]
    assert last_page_body["totalElements"] == page_size_one["totalElements"]
    empty_page = assert_history_page(
        request(base_url, token, "GET", f"/api/simulation/history?page={page_size_one['totalPages']}&pageSize=1"),
        page_size=1,
    )
    assert empty_page["data"] == [], empty_page
    assert empty_page["totalElements"] == page_size_one["totalElements"]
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
