"""Performance benchmark for Sprint 2 E2 (PERF-01 simulation run, PERF-02 history query)."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from typing import Any


REF_VOLTAGES = {
    0.5: 0.9995997494508316,
    1.0: 0.9991989968543008,
    1.25: 0.9989984318420351,
    1.5: 0.9987977407815526,
}
REF_LOADINGS = {
    0.5: 15.075318337797864,
    1.0: 30.16272930776694,
    1.25: 37.71098120136258,
    1.5: 45.262270281756926,
}
VOLT_TOL = 1e-8
LOAD_TOL = 1e-5


def http_request(
    url: str,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    body: bytes | None = None,
    timeout: float = 15.0,
) -> tuple[int, str, float, str | None]:
    req = urllib.request.Request(url, data=body, method=method)
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    t0 = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout) as resp:
            text = resp.read().decode("utf-8", errors="replace")
            return resp.status, text, (time.perf_counter() - t0) * 1000.0, None
    except urllib.error.HTTPError as exc:
        text = exc.read().decode("utf-8", errors="replace")
        return exc.code, text, (time.perf_counter() - t0) * 1000.0, None
    except Exception as exc:
        return 0, "", (time.perf_counter() - t0) * 1000.0, type(exc).__name__


def login(base_url: str, username: str, password: str) -> str:
    payload = json.dumps({"username": username, "password": password}).encode("utf-8")
    status, text, _, err = http_request(
        f"{base_url}/api/auth/login",
        method="POST",
        headers={"Content-Type": "application/json"},
        body=payload,
    )
    if status != 200 or err:
        raise RuntimeError(f"Login failed: status={status} err={err}")
    return json.loads(text)["token"]


def sample_docker_stats(containers: list[str]) -> list[dict[str, str]]:
    proc = subprocess.run(
        [
            "docker",
            "stats",
            "--no-stream",
            "--format",
            "{{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.MemPerc}}",
            *containers,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    rows = []
    for line in proc.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 4:
            rows.append({"name": parts[0], "cpu": parts[1], "memUsage": parts[2], "memPerc": parts[3]})
    return rows


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = math.ceil((pct / 100.0) * len(ordered)) - 1
    idx = max(0, min(idx, len(ordered) - 1))
    return round(ordered[idx], 2)


def validate_sim_response(status: int, text: str, load_factor: float) -> tuple[bool, str]:
    if status != 200:
        return False, f"http_{status}"
    try:
        data = json.loads(text)
        uuid.UUID(str(data["runId"]))
        if data.get("caseId") != "two-bus-20kv-v1":
            return False, "wrong_case"
        if data.get("converged") is not True:
            return False, "not_converged"
        buses = {b["id"]: float(b["voltagePu"]) for b in data["buses"]}
        lines = {l["id"]: float(l["loadingPercent"]) for l in data["lines"]}
        if abs(buses["BUS-SLACK"] - 1.0) > VOLT_TOL:
            return False, "slack_tol"
        if abs(buses["BUS-LOAD"] - REF_VOLTAGES[load_factor]) > VOLT_TOL:
            return False, "bus_load_tol"
        if abs(lines["LINE-1"] - REF_LOADINGS[load_factor]) > LOAD_TOL:
            return False, "line_tol"
        return True, "ok"
    except Exception as exc:
        return False, f"parse_{type(exc).__name__}"


def validate_history_response(status: int, text: str, expected_total: int | None) -> tuple[bool, str, int | None]:
    if status != 200:
        return False, f"http_{status}", None
    try:
        data = json.loads(text)
        total = int(data["totalElements"])
        if not isinstance(data.get("data"), list):
            return False, "bad_data", total
        if expected_total is not None and total != expected_total:
            return False, "total_changed", total
        return True, "ok", total
    except Exception as exc:
        return False, f"parse_{type(exc).__name__}", None


def run_stage(
    concurrency: int,
    duration_sec: float,
    fn,
) -> dict[str, Any]:
    deadline = time.perf_counter() + duration_sec
    latencies: list[float] = []
    ok_count = 0
    errors: dict[str, int] = {}

    def worker() -> tuple[list[float], int, dict[str, int]]:
        w_lats: list[float] = []
        w_ok = 0
        w_errs: dict[str, int] = {}
        while time.perf_counter() < deadline:
            ok, reason, lat = fn()
            w_lats.append(lat)
            if ok:
                w_ok += 1
            else:
                w_errs[reason] = w_errs.get(reason, 0) + 1
        return w_lats, w_ok, w_errs

    t_start = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as pool:
        futs = [pool.submit(worker) for _ in range(concurrency)]
        for fut in futs:
            wl, wo, we = fut.result()
            latencies.extend(wl)
            ok_count += wo
            for k, v in we.items():
                errors[k] = errors.get(k, 0) + v
    elapsed = time.perf_counter() - t_start
    total = len(latencies)
    return {
        "concurrency": concurrency,
        "durationSec": round(elapsed, 2),
        "totalRequests": total,
        "businessSuccess": ok_count,
        "errorCount": total - ok_count,
        "errorRatePct": round(((total - ok_count) / total * 100.0) if total else 0.0, 2),
        "throughputRps": round(ok_count / elapsed, 2) if elapsed > 0 else 0.0,
        "latencyMs": {
            "min": round(min(latencies), 2) if latencies else 0.0,
            "p50": percentile(latencies, 50),
            "p95": percentile(latencies, 95),
            "p99": percentile(latencies, 99),
            "max": round(max(latencies), 2) if latencies else 0.0,
        },
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Sprint 2 performance tests (PERF-01 & PERF-02)")
    parser.add_argument("--base-url", default="http://127.0.0.1:28280")
    parser.add_argument("--load-factor", type=float, default=1.25)
    parser.add_argument("--warmup-sec", type=float, default=10.0)
    parser.add_argument("--stage-sec", type=float, default=20.0)
    parser.add_argument("--levels", default="1,2,4,8")
    parser.add_argument("--page-size", type=int, default=20)
    parser.add_argument("--output", default="")
    args = parser.parse_args()

    username = os.environ.get("SC_SIM_USER", "")
    password = os.environ.get("SC_SIM_PASS", "")
    if not username or not password:
        print("Set SC_SIM_USER and SC_SIM_PASS environment variables.", file=sys.stderr)
        return 2

    levels = [int(x.strip()) for x in args.levels.split(",") if x.strip()]
    token = login(args.base_url, username, password)
    auth_headers = {"X-Authorization": f"Bearer {token}"}
    run_headers = {"Content-Type": "application/json", "X-Authorization": f"Bearer {token}"}
    run_body = json.dumps({"caseId": "two-bus-20kv-v1", "loadFactor": args.load_factor}).encode("utf-8")
    stat_containers = ["deploy-core-1", "deploy-simulation-1", "sconnect-postgres-1", "sconnect-redis-1"]

    def do_sim() -> tuple[bool, str, float]:
        st, txt, lat, err = http_request(
            f"{args.base_url}/api/simulation/run",
            method="POST",
            headers=run_headers,
            body=run_body,
        )
        if err:
            return False, err, lat
        ok, reason = validate_sim_response(st, txt, args.load_factor)
        return ok, reason, lat

    # PERF-01
    stats_before = sample_docker_stats(stat_containers)
    warmup = run_stage(1, args.warmup_sec, do_sim)
    perf01_stages = []
    for c in levels:
        stage = run_stage(c, args.stage_sec, do_sim)
        stage["containerStatsAfter"] = sample_docker_stats(stat_containers)
        perf01_stages.append(stage)

    # PERF-02
    st0, txt0, _, err0 = http_request(
        f"{args.base_url}/api/simulation/history?page=0&pageSize={args.page_size}",
        headers=auth_headers,
    )
    ok0, _, history_before = validate_history_response(st0, txt0, None)
    if not ok0 or history_before is None:
        raise RuntimeError(f"Failed to read initial history count: status={st0} err={err0}")

    def do_hist() -> tuple[bool, str, float]:
        st, txt, lat, err = http_request(
            f"{args.base_url}/api/simulation/history?page=0&pageSize={args.page_size}",
            headers=auth_headers,
        )
        if err:
            return False, err, lat
        ok, reason, _ = validate_history_response(st, txt, history_before)
        return ok, reason, lat

    hist_warmup = run_stage(1, max(5.0, args.warmup_sec / 2.0), do_hist)
    perf02_stages = []
    for c in levels:
        stage = run_stage(c, args.stage_sec, do_hist)
        stage["containerStatsAfter"] = sample_docker_stats(stat_containers)
        perf02_stages.append(stage)

    st1, txt1, _, _ = http_request(
        f"{args.base_url}/api/simulation/history?page=0&pageSize={args.page_size}",
        headers=auth_headers,
    )
    _, _, history_after = validate_history_response(st1, txt1, None)

    report = {
        "config": {
            "baseUrl": args.base_url,
            "caseId": "two-bus-20kv-v1",
            "loadFactor": args.load_factor,
            "warmupSec": args.warmup_sec,
            "stageSec": args.stage_sec,
            "concurrencyLevels": levels,
            "historyPage": 0,
            "historyPageSize": args.page_size,
        },
        "statsBefore": stats_before,
        "perf01": {"warmup": warmup, "stages": perf01_stages},
        "perf02": {
            "historyTotalBefore": history_before,
            "historyTotalAfter": history_after,
            "historyUnchanged": history_before == history_after,
            "warmup": hist_warmup,
            "stages": perf02_stages,
        },
    }

    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
