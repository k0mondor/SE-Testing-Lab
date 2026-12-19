"""Real Sprint 3 core/HTTP/PostgreSQL verification against the temporary pandapower harness."""
import json
import math
import os
import subprocess
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

BASE = os.environ["CORE_URL"].rstrip("/")
ACCOUNTS = json.loads(Path(os.environ["ACCOUNTS_FILE"]).read_text())
EVIDENCE = Path(os.environ["EVIDENCE_JSON"])
S1_VENV = Path(os.environ["S1_VENV"])
S1_PORT = int(os.environ.get("S1_PORT", "18080"))
TWO = "two-bus-20kv-v1"
THREE = "three-bus-20kv-v1"
LEGACY = "10000000-0000-0000-0000-000000000099"
MISSING = object()
STEPS = []


def expect(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, received {actual!r}")
    STEPS.append(label)
    print(f"PASS {label}")


def http(method, path, body=MISSING, token=None, raw=None, content_type="application/json"):
    headers = {"Accept": "application/json"}
    if content_type:
        headers["Content-Type"] = content_type
    if token:
        headers["X-Authorization"] = "Bearer " + token
    payload = raw if raw is not None else (None if body is MISSING else json.dumps(body).encode())
    try:
        with urlopen(Request(BASE + path, data=payload, headers=headers, method=method), timeout=20) as response:
            data, status = response.read(), response.status
    except HTTPError as error:
        data, status = error.read(), error.code
    try:
        parsed = json.loads(data) if data else None
    except (UnicodeDecodeError, json.JSONDecodeError):
        parsed = None
    return status, parsed, data.decode(errors="replace")


def expect_error(label, response, status, code, message):
    actual_status, body, raw = response
    expect(label + " HTTP status", actual_status, status)
    expect(label + " error code", body.get("error", {}).get("code"), code)
    expect(label + " safe message", body.get("error", {}).get("message"), message)
    for marker in ("internal", "secret", "http://", "Exception", "java."):
        if marker in raw:
            raise AssertionError(label + " leaked " + marker)


def login(name):
    account = ACCOUNTS[name]
    status, body, _ = http("POST", "/api/auth/login", {"username": account["email"], "password": account["password"]})
    expect(name + " real password login", status, 200)
    status, profile, _ = http("GET", "/api/auth/user", token=body["token"])
    expect(name + " profile role", (status, profile.get("authority")), (200, account["authority"]))
    return account, body["token"]


def start_service():
    env = os.environ.copy()
    env["PYTHONPATH"] = str(Path(__file__).resolve().parent)
    env.setdefault("OPENBLAS_NUM_THREADS", "1")
    process = subprocess.Popen([
        str(S1_VENV / "waitress-serve"), f"--listen=127.0.0.1:{S1_PORT}", "--threads=2", "reference_service:app",
    ], cwd=Path(__file__).resolve().parent, env=env, stdin=subprocess.DEVNULL,
       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise AssertionError("pandapower harness exited")
        try:
            with urlopen(f"http://127.0.0.1:{S1_PORT}/health", timeout=2) as response:
                if response.status == 200:
                    return process
        except (HTTPError, URLError, TimeoutError):
            time.sleep(0.2)
    process.terminate()
    raise AssertionError("pandapower harness did not become ready")


def stop_service(process):
    process.terminate()
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait(timeout=5)
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline:
        try:
            urlopen(f"http://127.0.0.1:{S1_PORT}/health", timeout=1)
            time.sleep(0.1)
        except (HTTPError, URLError, TimeoutError):
            return
    raise AssertionError("pandapower harness did not stop")


def forward_backward(loads):
    """Independent radial fixed-point solution on documented per-unit base (no pandapower)."""
    base = {item["busId"]: complex(float(item["pMw"]), float(item["qMvar"])) for item in loads}
    z = complex(0.0005, 0.001)
    va, vb = 1 + 0j, 1 + 0j
    for _ in range(100):
        ib = (base["BUS-B"] / vb).conjugate()
        ia = (base["BUS-A"] / va).conjugate() + ib
        new_a, new_b = 1 - z * ia, None
        new_b = new_a - z * ib
        if max(abs(new_a - va), abs(new_b - vb)) < 1e-15:
            va, vb = new_a, new_b
            break
        va, vb = new_a, new_b
    ib = (base["BUS-B"] / vb).conjugate()
    ia = (base["BUS-A"] / va).conjugate() + ib
    ibase_ka = 1 / (math.sqrt(3) * 20)
    return {
        "BUS-SLACK": 1.0, "BUS-A": abs(va), "BUS-B": abs(vb),
        "LINE-1": abs(ia) * ibase_ka / 0.1 * 100,
        "LINE-2": abs(ib) * ibase_ka / 0.1 * 100,
    }


def loads(*items):
    return [{"busId": bus, "pMw": p, "qMvar": q} for bus, p, q in items]


def numeric_loads_equal(expected, actual):
    if not isinstance(actual, list) or len(actual) != len(expected):
        return False
    for left, right in zip(expected, actual):
        if set(right) != {"busId", "pMw", "qMvar"} or left["busId"] != right["busId"]:
            return False
        if float(left["pMw"]) != float(right["pMw"]) or float(left["qMvar"]) != float(right["qMvar"]):
            return False
    return True


record = {"twoBus": [], "threeBus": [], "checks": STEPS}
a1, token_a1 = login("engineer_a1")
a2, token_a2 = login("engineer_a2")
b1, token_b1 = login("engineer_b1")

# A pre-existing 4.4.2-format row remains readable with loadFactor and without a synthetic loads snapshot.
status, old_page, _ = http("GET", "/api/simulation/history?page=0&pageSize=100", token=token_a1)
expect("legacy history page", (status, old_page["totalElements"]), (200, 1))
legacy_item = old_page["data"][0]
expect("legacy list identity", (legacy_item["runId"], legacy_item["caseId"], legacy_item["loadFactor"]),
       (LEGACY, TWO, 1.25))
expect("legacy list omits inapplicable loads", "loads" in legacy_item, False)
status, legacy_detail, _ = http("GET", "/api/simulation/history/" + LEGACY, token=token_a1)
expect("legacy detail compatibility", (status, legacy_detail["loadFactor"], legacy_detail["result"]["runId"]),
       (200, 1.25, LEGACY))
expect("legacy detail omits loads", "loads" in legacy_detail, False)
record["legacy"] = legacy_detail

service = start_service()
try:
    baseline = int(time.time() * 1000)
    status, two_body, _ = http("POST", "/api/simulation/run", {"caseId": TWO, "loadFactor": 1.5}, token=token_a1)
    finished = int(time.time() * 1000)
    expect("two-bus factor regression", status, 200)
    expect("two-bus shape preserved", set(two_body), {"runId", "caseId", "loadFactor", "converged", "buses", "lines"})
    expect("two-bus factor value", (float(two_body["loadFactor"]), two_body["caseId"]), (1.5, TWO))
    record["twoBus"].append(two_body)

    a1_runs = []
    scenarios = [
        ("default", loads(("BUS-A", 1, 0.3), ("BUS-B", 1, 0.3))),
        ("B active raised", loads(("BUS-A", 1, 0.3), ("BUS-B", 1.5, 0.3))),
        ("B reactive changed", loads(("BUS-A", 1, 0.3), ("BUS-B", 1, 0.5))),
        ("B active and reactive", loads(("BUS-A", 1, 0.3), ("BUS-B", 1.5, 0.5))),
        ("zero loads", loads(("BUS-A", 0, 0), ("BUS-B", 0, 0))),
        ("reversed order and upper bounds", loads(("BUS-B", 2, 0.6), ("BUS-A", 0, 0))),
    ]
    max_v_error = max_p_error = 0.0
    for name, snapshot in scenarios:
        status, actual, raw = http("POST", "/api/simulation/run", {"caseId": THREE, "loads": snapshot}, token=token_a1)
        if status != 200:
            raise AssertionError(f"{name}: {status} {raw}")
        expect(name + " public fields", set(actual), {"runId", "caseId", "loads", "converged", "buses", "lines"})
        expect(name + " case and convergence", (actual["caseId"], actual["converged"]), (THREE, True))
        expect(name + " no loadFactor", "loadFactor" in actual, False)
        if not numeric_loads_equal(snapshot, actual["loads"]):
            raise AssertionError(name + " public snapshot mismatch")
        print(f"PASS {name} returns submitted loads snapshot")
        STEPS.append(name + " public snapshot")
        ref = forward_backward(snapshot)
        buses = {item["id"]: item["voltagePu"] for item in actual["buses"]}
        lines = {item["id"]: item["loadingPercent"] for item in actual["lines"]}
        expect(name + " bus IDs", set(buses), {"BUS-SLACK", "BUS-A", "BUS-B"})
        expect(name + " line IDs", set(lines), {"LINE-1", "LINE-2"})
        for bus in ("BUS-SLACK", "BUS-A", "BUS-B"):
            error = abs(buses[bus] - ref[bus])
            max_v_error = max(max_v_error, error)
            if error > 1e-8:
                raise AssertionError(f"{name} {bus} absolute voltage error {error}")
            STEPS.append(f"{name} {bus} voltage")
        for line in ("LINE-1", "LINE-2"):
            error = abs(lines[line] - ref[line])
            max_p_error = max(max_p_error, error)
            if error > 1e-5:
                raise AssertionError(f"{name} {line} loading error {error}")
            STEPS.append(f"{name} {line} loading")
        print(f"PASS {name} independent radial reference: A={buses['BUS-A']:.12f} pu, "
              f"B={buses['BUS-B']:.12f} pu, LINE-1={lines['LINE-1']:.8f}%, LINE-2={lines['LINE-2']:.8f}%")
        status, detail, _ = http("GET", "/api/simulation/history/" + actual["runId"], token=token_a1)
        expect(name + " detail stored result", (status, detail.get("result")), (200, actual))
        if not numeric_loads_equal(snapshot, detail.get("loads")):
            raise AssertionError(name + " detail snapshot mismatch")
        expect(name + " detail no loadFactor", "loadFactor" in detail or "errorCode" in detail, False)
        created = int(__import__("datetime").datetime.fromisoformat(detail["createdAt"].replace("Z", "+00:00")).timestamp() * 1000)
        if not baseline - 5000 <= created <= finished + 120000:
            raise AssertionError(name + " createdAt outside run window")
        a1_runs.append(actual)
    record["threeBus"] = a1_runs
    record["maxReferenceErrors"] = {"voltagePu": max_v_error, "loadingPercentagePoints": max_p_error}
    print(f"PASS all three-bus values within tolerance: max voltage error={max_v_error:.3g} pu, "
          f"max loading error={max_p_error:.3g} percentage points")
    STEPS.append("independent radial reference for all scenarios")

    # Rejection and unknown-case behavior before accepted requests are persisted.
    status, before_reject, _ = http("GET", "/api/simulation/history?page=0&pageSize=100", token=token_a1)
    expect("owner count before rejected requests", (status, before_reject["totalElements"]), (200, 1 + 1 + len(a1_runs)))
    valid = loads(("BUS-A", 1, 0.3), ("BUS-B", 1, 0.3))
    invalid_bodies = [
        ("missing loads", {"caseId": THREE}),
        ("mixed factor and loads", {"caseId": THREE, "loadFactor": 1.0, "loads": valid}),
        ("two-bus mixed loads", {"caseId": TWO, "loads": valid}),
        ("duplicate bus", {"caseId": THREE, "loads": loads(("BUS-A", 1, 0.3), ("BUS-A", 1, 0.3))}),
        ("P above maximum", {"caseId": THREE, "loads": loads(("BUS-A", 2.00001, 0.3), ("BUS-B", 1, 0.3))}),
        ("Q above maximum", {"caseId": THREE, "loads": loads(("BUS-A", 1, 0.3), ("BUS-B", 1, 0.60001))}),
        ("boolean P", {"caseId": THREE, "loads": [{"busId": "BUS-A", "pMw": True, "qMvar": 0.3}, valid[1]]}),
        ("forged owner", {"caseId": THREE, "loads": valid, "tenantId": b1["tenant_id"], "userId": b1["user_id"]}),
        ("unknown model with loads", {"caseId": "unknown-model", "loads": valid}),
    ]
    for label, payload in invalid_bodies:
        expect_error("reject " + label, http("POST", "/api/simulation/run", payload, token=token_a1),
                     400, "INVALID_INPUT", "输入参数错误")
    expect_error("preserve G0 unknown case", http("POST", "/api/simulation/run", {"caseId": "unknown-model"}, token=token_a1),
                 404, "UNKNOWN_CASE", "算例不存在")
    expect_error("reject duplicate load key", http("POST", "/api/simulation/run", token=token_a1,
                 raw=('{"caseId":"' + THREE + '","loads":' + json.dumps(valid) + ',"loads":' + json.dumps(valid) + '}').encode()),
                 400, "INVALID_INPUT", "输入参数错误")
    status, after_reject, _ = http("GET", "/api/simulation/history?page=0&pageSize=100", token=token_a1)
    expect("rejected requests leave history unchanged", (status, after_reject["totalElements"]),
           (200, before_reject["totalElements"]))

    # Tenant B owns a three-bus success. A1/A2 cannot see it, B1 cannot see A1's records.
    b_loads = loads(("BUS-B", 1.2, 0.4), ("BUS-A", 0.8, 0.2))
    status, b_run, _ = http("POST", "/api/simulation/run", {"caseId": THREE, "loads": b_loads}, token=token_b1)
    expect("tenant B three-bus run", status, 200)
    record["tenantB"] = b_run
    status, a2_page, _ = http("GET", "/api/simulation/history?page=0&pageSize=100", token=token_a2)
    expect("same-tenant engineer A2 sees no A1 data", (status, a2_page["totalElements"]), (200, 0))
    status, b_page, _ = http("GET", "/api/simulation/history?page=0&pageSize=100", token=token_b1)
    expect("tenant B sees only own record", (status, b_page["totalElements"], b_page["data"][0]["runId"]),
           (200, 1, b_run["runId"]))
    expect("tenant B list shows model and snapshot", numeric_loads_equal(b_loads, b_page["data"][0].get("loads")), True)
    expect("tenant B list omits factor/result", "loadFactor" in b_page["data"][0] or "result" in b_page["data"][0], False)
    for actor, token in (("A2", token_a2), ("B1", token_b1)):
        expect_error(actor + " cannot read A1 detail", http("GET", "/api/simulation/history/" + a1_runs[0]["runId"], token=token),
                     404, "HISTORY_NOT_FOUND", "历史记录不存在")
    expect_error("A1 cannot read B1 detail", http("GET", "/api/simulation/history/" + b_run["runId"], token=token_a1),
                 404, "HISTORY_NOT_FOUND", "历史记录不存在")
    status, forged_page, _ = http("GET", f"/api/simulation/history?page=0&pageSize=100&tenantId={b1['tenant_id']}&userId={b1['user_id']}", token=token_a1)
    expect("forged owner query ignored", (status, forged_page["totalElements"]), (200, before_reject["totalElements"]))

    # Real accepted downstream failure retains the load snapshot, then the same service recovers.
    stop_service(service)
    service = None
    failed_loads = loads(("BUS-A", 0.8, 0.2), ("BUS-B", 0.3, 0.1))
    outage_start = int(time.time() * 1000)
    status, failed, failed_raw = http("POST", "/api/simulation/run", {"caseId": THREE, "loads": failed_loads}, token=token_a1)
    outage_end = int(time.time() * 1000)
    expect_error("real stopped solver maps to 503", (status, failed, failed_raw), 503, "SIMULATION_UNAVAILABLE", "仿真服务不可用")
    service = start_service()
    status, recovery, _ = http("POST", "/api/simulation/run", {"caseId": THREE, "loads": failed_loads}, token=token_a1)
    expect("restored solver three-bus retry", status, 200)
    expect("recovery snapshot", numeric_loads_equal(failed_loads, recovery["loads"]), True)
    status, final_page, _ = http("GET", "/api/simulation/history?page=0&pageSize=100", token=token_a1)
    expect("failure and recovery both retained", (status, final_page["totalElements"]),
           (200, before_reject["totalElements"] + 2))
    failed_item = next(item for item in final_page["data"] if item["status"] == "SIMULATION_UNAVAILABLE")
    expect("failed list summary", (failed_item["caseId"], failed_item["errorCode"]), (THREE, "SIMULATION_UNAVAILABLE"))
    expect("failed list no loadFactor/result", "loadFactor" in failed_item or "result" in failed_item, False)
    expect("failed list snapshot", numeric_loads_equal(failed_loads, failed_item["loads"]), True)
    status, failed_detail, _ = http("GET", "/api/simulation/history/" + failed_item["runId"], token=token_a1)
    expect("failed detail status and code", (status, failed_detail["status"], failed_detail["errorCode"]),
           (200, "SIMULATION_UNAVAILABLE", "SIMULATION_UNAVAILABLE"))
    expect("failed detail no result/loadFactor", "result" in failed_detail or "loadFactor" in failed_detail, False)
    expect("failed detail retains snapshot", numeric_loads_equal(failed_loads, failed_detail["loads"]), True)
    created = int(__import__("datetime").datetime.fromisoformat(failed_detail["createdAt"].replace("Z", "+00:00")).timestamp() * 1000)
    if not outage_start - 5 <= created <= outage_end + 5:
        raise AssertionError("failed createdAt outside actual request interval")
    record["failedThreeBus"] = failed_detail
    record["recoveryThreeBus"] = recovery
    record["finalA1Total"] = final_page["totalElements"]

    # Stable paging over the complete owner dataset after mixed legacy/new/failure rows.
    status, all_page, _ = http("GET", "/api/simulation/history?page=0&pageSize=100", token=token_a1)
    expected_ids = [row["runId"] for row in all_page["data"]]
    for size in (1, 2, 3, 100):
        collected, pages = [], math.ceil(len(expected_ids) / size)
        for page in range(pages + 1):
            status, chunk, _ = http("GET", f"/api/simulation/history?page={page}&pageSize={size}", token=token_a1)
            expect(f"paging size={size} page={page}", (status, chunk["totalElements"], chunk["totalPages"], chunk["hasNext"]),
                   (200, len(expected_ids), pages, page + 1 < pages))
            collected.extend(row["runId"] for row in chunk["data"])
        expect(f"paging size={size} order stable", collected, expected_ids)
finally:
    if service is not None:
        stop_service(service)

EVIDENCE.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
print(f"PASS Sprint 3 real HTTP verification complete: {len(STEPS)} checks")
