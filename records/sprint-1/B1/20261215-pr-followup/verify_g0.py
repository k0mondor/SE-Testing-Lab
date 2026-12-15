"""Exercise the confirmed G0 core contract without printing credentials or tokens."""
import json
import os
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = os.environ["CORE_URL"].rstrip("/")
ACCOUNTS = json.loads(Path(os.environ["ACCOUNTS_FILE"]).read_text())
REFERENCE = json.loads(Path(os.environ["S1_REFERENCE"]).read_text())
CANONICAL = b'{"caseId":"two-bus-20kv-v1"}'
MISSING = object()


def request(method, path, body=MISSING, token=None, raw=None, content_type="application/json"):
    headers = {}
    if content_type:
        headers["Content-Type"] = content_type
    if token:
        headers["X-Authorization"] = "Bearer " + token
    if raw is not None:
        payload = raw
    elif body is MISSING:
        payload = None
    else:
        payload = json.dumps(body).encode()
    req = Request(BASE + path, data=payload, headers=headers, method=method)
    try:
        with urlopen(req, timeout=20) as response:
            status, response_body = response.status, response.read()
    except HTTPError as error:
        status, response_body = error.code, error.read()
    try:
        parsed = json.loads(response_body) if response_body else None
    except (UnicodeDecodeError, json.JSONDecodeError):
        parsed = None
    return status, parsed, response_body.decode(errors="replace")


def expect(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, received {actual!r}")
    print(f"PASS {label}")


def expect_error(label, response, status, code, message):
    actual_status, body, raw = response
    expect(label, actual_status, status)
    if not isinstance(body, dict) or set(body) != {"error"}:
        raise AssertionError(label + ": missing safe error envelope")
    expect(label + " code", body["error"].get("code"), code)
    expect(label + " message", body["error"].get("message"), message)
    if any(marker in raw.lower() for marker in ("http://", "https://", "simulation:", "secret-token", "internal.invalid")):
        raise AssertionError(label + ": leaked internal information")


status, login, _ = request("POST", "/api/auth/login", {
    "username": ACCOUNTS["engineer"]["email"],
    "password": ACCOUNTS["engineer"]["password"],
})
expect("real engineer password login", status, 200)
engineer = login["token"]

for name in ("sys_admin", "tenant_admin", "customer"):
    status, pair, _ = request("POST", "/api/auth/login", {
        "username": ACCOUNTS[name]["email"], "password": ACCOUNTS[name]["password"],
    })
    expect(name + " real login", status, 200)
    status, body, _ = request("POST", "/api/simulation/run", raw=CANONICAL, token=pair["token"])
    expect(name + " run denied", status, 403)

status, _, _ = request("POST", "/api/simulation/run", raw=CANONICAL)
expect("anonymous run denied", status, 401)

run_ids = []
for label in ("first real solve", "second real solve"):
    status, body, _ = request("POST", "/api/simulation/run", raw=CANONICAL, token=engineer)
    expect(label, status, 200)
    if set(body) != {"runId", "caseId", "converged", "buses", "lines"}:
        raise AssertionError(label + ": unexpected public response fields")
    run_id = body["runId"]
    if not re.fullmatch(r"[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}", run_id):
        raise AssertionError(label + ": runId is not UUID v4")
    run_ids.append(run_id)
    expect(label + " convergence", body["converged"], True)
    expect(label + " case", body["caseId"], "two-bus-20kv-v1")
    buses = {row["id"]: row["voltagePu"] for row in body["buses"]}
    lines = {row["id"]: row["loadingPercent"] for row in body["lines"]}
    expect(label + " bus set", set(buses), {"BUS-SLACK", "BUS-LOAD"})
    expect(label + " line set", set(lines), {"LINE-1"})
    for bus_id, expected in REFERENCE["reference"]["buses"].items():
        if abs(buses[bus_id] - expected) > REFERENCE["absoluteTolerances"]["voltagePu"]:
            raise AssertionError(label + " voltage outside tolerance: " + bus_id)
    for line_id, expected in REFERENCE["reference"]["lines"].items():
        if abs(lines[line_id] - expected) > REFERENCE["absoluteTolerances"]["loadingPercentagePoints"]:
            raise AssertionError(label + " loading outside tolerance: " + line_id)
expect("distinct runIds", len(set(run_ids)), 2)

expect_error("empty object rejected",
             request("POST", "/api/simulation/run", raw=b"{}", token=engineer),
             400, "INVALID_INPUT", "输入参数错误")
expect_error("extra tenant field rejected",
             request("POST", "/api/simulation/run", raw=b'{"caseId":"two-bus-20kv-v1","tenantId":"forged"}', token=engineer),
             400, "INVALID_INPUT", "输入参数错误")
expect_error("duplicate field rejected",
             request("POST", "/api/simulation/run", raw=b'{"caseId":"two-bus-20kv-v1","caseId":"two-bus-20kv-v1"}', token=engineer),
             400, "INVALID_INPUT", "输入参数错误")
expect_error("malformed JSON rejected",
             request("POST", "/api/simulation/run", raw=b"{", token=engineer),
             400, "INVALID_INPUT", "输入参数错误")
expect_error("empty body rejected",
             request("POST", "/api/simulation/run", raw=b"", token=engineer),
             400, "INVALID_INPUT", "输入参数错误")
expect_error("unknown case",
             request("POST", "/api/simulation/run", raw=b'{"caseId":"missing"}', token=engineer),
             404, "UNKNOWN_CASE", "算例不存在")
expect_error("non-JSON media type",
             request("POST", "/api/simulation/run", raw=CANONICAL, token=engineer, content_type="text/plain"),
             415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误")

at_limit = CANONICAL + b" " * (4096 - len(CANONICAL))
expect("4096-byte request accepted", request("POST", "/api/simulation/run", raw=at_limit, token=engineer)[0], 200)
over_limit = at_limit + b" "
expect_error("4097-byte request rejected",
             request("POST", "/api/simulation/run", raw=over_limit, token=engineer),
             413, "PAYLOAD_TOO_LARGE", "请求体过大")

print("SUMMARY confirmed G0 HTTP contract passed")
