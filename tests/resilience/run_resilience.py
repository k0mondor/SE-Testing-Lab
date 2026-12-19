"""Fault recovery and HA inspection for Sprint 2 E2 (REC-01, REC-02, HA-01)."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from typing import Any


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def run_cmd(args: list[str], timeout: int = 60) -> tuple[int, str, str]:
    proc = subprocess.run(args, capture_output=True, text=True, timeout=timeout, check=False)
    return proc.returncode, proc.stdout.strip(), proc.stderr.strip()


def http_request(
    url: str,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    body: bytes | None = None,
    timeout: float = 12.0,
) -> tuple[int, str, float, str | None]:
    req = urllib.request.Request(url, data=body, method=method)
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    t0 = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace"), round((time.perf_counter() - t0) * 1000.0, 1), None
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode("utf-8", errors="replace"), round((time.perf_counter() - t0) * 1000.0, 1), None
    except Exception as exc:
        return 0, "", round((time.perf_counter() - t0) * 1000.0, 1), type(exc).__name__


def login(base_url: str, username: str, password: str) -> str:
    st, txt, _, err = http_request(
        f"{base_url}/api/auth/login",
        method="POST",
        headers={"Content-Type": "application/json"},
        body=json.dumps({"username": username, "password": password}).encode("utf-8"),
    )
    if st != 200 or err:
        raise RuntimeError(f"Login failed: HTTP {st} {err}")
    return json.loads(txt)["token"]


def parse_error_code(text: str) -> str | None:
    try:
        obj = json.loads(text)
        if isinstance(obj, dict) and isinstance(obj.get("error"), dict):
            return obj["error"].get("code")
    except Exception:
        pass
    return None


def get_history_total(base_url: str, token: str) -> int:
    st, txt, _, _ = http_request(
        f"{base_url}/api/simulation/history?page=0&pageSize=1",
        headers={"X-Authorization": f"Bearer {token}"},
    )
    if st != 200:
        raise RuntimeError(f"History read failed: HTTP {st}")
    return int(json.loads(txt)["totalElements"])


def run_rec01(base_url: str, token: str, sim_container: str) -> dict[str, Any]:
    run_headers = {"Content-Type": "application/json", "X-Authorization": f"Bearer {token}"}
    auth_headers = {"X-Authorization": f"Bearer {token}"}
    body = b'{"caseId":"two-bus-20kv-v1","loadFactor":1.0}'

    # Baseline
    st_base, txt_base, lat_base, _ = http_request(f"{base_url}/api/simulation/run", "POST", run_headers, body)
    if st_base != 200:
        raise RuntimeError(f"REC-01 baseline failed: HTTP {st_base}")
    baseline_run_id = json.loads(txt_base)["runId"]
    history_before = get_history_total(base_url, token)

    # Stop simulation container
    t_stop_utc = utc_now()
    t_stop_mono = time.perf_counter()
    rc_stop, _, err_stop = run_cmd(["docker", "stop", sim_container])
    if rc_stop != 0:
        raise RuntimeError(f"Failed to stop {sim_container}: {err_stop}")

    # Fault window probes
    fault_probes: list[dict[str, Any]] = []
    for i in range(3):
        st, txt, lat, err = http_request(f"{base_url}/api/simulation/run", "POST", run_headers, body)
        fault_probes.append(
            {
                "attempt": i + 1,
                "timestamp": utc_now(),
                "httpStatus": st,
                "errorCode": parse_error_code(txt),
                "latencyMs": lat,
                "clientError": err,
            }
        )

    # Verify platform auth & existing history still work during simulation outage
    st_auth, _, lat_auth, _ = http_request(f"{base_url}/api/auth/user", "GET", auth_headers)
    st_hist, txt_hist, lat_hist, _ = http_request(
        f"{base_url}/api/simulation/history/{baseline_run_id}", "GET", auth_headers
    )
    history_during = get_history_total(base_url, token)

    # Start simulation container again (preserving all volumes)
    t_start_utc = utc_now()
    t_start_mono = time.perf_counter()
    rc_start, _, err_start = run_cmd(["docker", "start", sim_container])
    if rc_start != 0:
        raise RuntimeError(f"Failed to start {sim_container}: {err_start}")

    # Wait for health + first success + 3 consecutive successes
    t_healthy_utc = None
    t_healthy_sec = None
    t_first_ok_utc = None
    t_first_ok_sec = None
    t_stable_ok_utc = None
    t_stable_ok_sec = None
    consecutive = 0
    recovery_probes: list[dict[str, Any]] = []
    deadline = time.perf_counter() + 90.0

    while time.perf_counter() < deadline:
        if t_healthy_utc is None:
            rc_h, out_h, _ = run_cmd(
                ["docker", "inspect", sim_container, "--format", "{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}"]
            )
            if rc_h == 0 and out_h == "healthy":
                t_healthy_utc = utc_now()
                t_healthy_sec = round(time.perf_counter() - t_start_mono, 2)

        st, txt, lat, err = http_request(f"{base_url}/api/simulation/run", "POST", run_headers, body)
        probe = {
            "timestamp": utc_now(),
            "httpStatus": st,
            "errorCode": parse_error_code(txt) if st != 200 else None,
            "latencyMs": lat,
            "clientError": err,
        }
        recovery_probes.append(probe)
        if st == 200:
            consecutive += 1
            if t_first_ok_utc is None:
                t_first_ok_utc = probe["timestamp"]
                t_first_ok_sec = round(time.perf_counter() - t_start_mono, 2)
            if consecutive >= 3:
                t_stable_ok_utc = probe["timestamp"]
                t_stable_ok_sec = round(time.perf_counter() - t_start_mono, 2)
                break
        else:
            consecutive = 0
        time.sleep(1.0)

    # Wait briefly if healthcheck hadn't flipped to healthy yet (interval is 10s)
    if t_healthy_utc is None:
        h_deadline = time.perf_counter() + 25.0
        while time.perf_counter() < h_deadline:
            rc_h, out_h, _ = run_cmd(
                ["docker", "inspect", sim_container, "--format", "{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}"]
            )
            if rc_h == 0 and out_h == "healthy":
                t_healthy_utc = utc_now()
                t_healthy_sec = round(time.perf_counter() - t_start_mono, 2)
                break
            time.sleep(1.0)

    history_after = get_history_total(base_url, token)
    st_old, _, _, _ = http_request(f"{base_url}/api/simulation/history/{baseline_run_id}", "GET", auth_headers)

    return {
        "targetContainer": sim_container,
        "baselineRunId": baseline_run_id,
        "baselineLatencyMs": lat_base,
        "historyBefore": history_before,
        "stopUtc": t_stop_utc,
        "faultProbes": fault_probes,
        "duringOutage": {
            "authUserHttp": st_auth,
            "authUserLatencyMs": lat_auth,
            "baselineHistoryDetailHttp": st_hist,
            "baselineHistoryDetailLatencyMs": lat_hist,
            "historyTotalDuringOutage": history_during,
        },
        "startUtc": t_start_utc,
        "healthyUtc": t_healthy_utc,
        "healthySecFromStart": t_healthy_sec,
        "firstSuccessUtc": t_first_ok_utc,
        "firstSuccessSecFromStart": t_first_ok_sec,
        "threeConsecutiveSuccessUtc": t_stable_ok_utc,
        "threeConsecutiveSuccessSecFromStart": t_stable_ok_sec,
        "totalOutageSec": round(time.perf_counter() - t_stop_mono, 2),
        "recoveryProbes": recovery_probes,
        "historyAfter": history_after,
        "baselineDetailAfterHttp": st_old,
        "passed": bool(
            t_first_ok_utc is not None
            and t_stable_ok_utc is not None
            and st_auth == 200
            and st_hist == 200
            and st_old == 200
            and history_after > history_before
        ),
    }


def run_rec02(base_url: str, username: str, password: str, core_container: str) -> dict[str, Any]:
    token = login(base_url, username, password)
    auth_headers = {"X-Authorization": f"Bearer {token}"}
    run_headers = {"Content-Type": "application/json", "X-Authorization": f"Bearer {token}"}

    st_list, txt_list, _, _ = http_request(f"{base_url}/api/simulation/history?page=0&pageSize=1", "GET", auth_headers)
    if st_list != 200:
        raise RuntimeError(f"REC-02 pre-check history failed: HTTP {st_list}")
    parsed = json.loads(txt_list)
    history_before = int(parsed["totalElements"])
    latest_run_id = parsed["data"][0]["runId"] if parsed["data"] else None

    t_restart_utc = utc_now()
    t_restart_mono = time.perf_counter()
    rc, _, err = run_cmd(["docker", "restart", core_container], timeout=120)
    if rc != 0:
        raise RuntimeError(f"Failed to restart {core_container}: {err}")

    t_setup_ready_utc = None
    t_setup_ready_sec = None
    downtime_probes = 0
    deadline = time.perf_counter() + 240.0
    while time.perf_counter() < deadline:
        st, txt, _, _ = http_request(f"{base_url}/api/noauth/setup/state", "GET", timeout=5.0)
        if st == 200:
            try:
                if json.loads(txt).get("status") == "READY":
                    t_setup_ready_utc = utc_now()
                    t_setup_ready_sec = round(time.perf_counter() - t_restart_mono, 2)
                    break
            except Exception:
                pass
        downtime_probes += 1
        time.sleep(2.0)

    if t_setup_ready_utc is None:
        return {"passed": False, "reason": "core setup readiness timeout after 240s"}

    # Re-login and verify existing history + fresh simulation run
    token2 = login(base_url, username, password)
    auth_headers2 = {"X-Authorization": f"Bearer {token2}"}
    run_headers2 = {"Content-Type": "application/json", "X-Authorization": f"Bearer {token2}"}

    history_after_restart = get_history_total(base_url, token2)
    old_detail_http = None
    if latest_run_id:
        old_detail_http, _, _, _ = http_request(
            f"{base_url}/api/simulation/history/{latest_run_id}", "GET", auth_headers2
        )

    st_run, txt_run, lat_run, _ = http_request(
        f"{base_url}/api/simulation/run",
        "POST",
        run_headers2,
        b'{"caseId":"two-bus-20kv-v1","loadFactor":1.25}',
    )
    history_after_run = get_history_total(base_url, token2)

    return {
        "targetContainer": core_container,
        "restartUtc": t_restart_utc,
        "setupReadyUtc": t_setup_ready_utc,
        "setupReadySec": t_setup_ready_sec,
        "downtimeProbeCount": downtime_probes,
        "historyBefore": history_before,
        "historyAfterRestart": history_after_restart,
        "latestRunIdChecked": latest_run_id,
        "latestRunDetailAfterHttp": old_detail_http,
        "postRestartRunHttp": st_run,
        "postRestartRunLatencyMs": lat_run,
        "historyAfterPostRestartRun": history_after_run,
        "passed": bool(
            history_after_restart == history_before
            and (latest_run_id is None or old_detail_http == 200)
            and st_run == 200
            and history_after_run == history_before + 1
        ),
    }


def check_ha01() -> dict[str, Any]:
    rc, out, _ = run_cmd(
        ["docker", "ps", "--filter", "label=com.docker.compose.service=simulation", "--format", "{{.Names}}"]
    )
    replicas = [line.strip() for line in out.splitlines() if line.strip()] if rc == 0 else []
    if len(replicas) < 2:
        return {
            "status": "BLOCKED",
            "simulationReplicas": replicas,
            "reason": "Current Compose deployment runs a single simulation container and a single core container without an active multi-replica load balancer.",
            "nextStep": "Single-host dual-instance simulation failover requires leader confirmation of an internal reverse-proxy/DNS routing config (e.g. nginx upstream with health checks over sconnect_net).",
        }
    return {"status": "READY_FOR_FAILOVER", "simulationReplicas": replicas}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Sprint 2 resilience checks (REC-01, REC-02, HA-01)")
    parser.add_argument("--base-url", default="http://127.0.0.1:28280")
    parser.add_argument("--sim-container", default="deploy-simulation-1")
    parser.add_argument("--core-container", default="deploy-core-1")
    parser.add_argument("--output", default="")
    args = parser.parse_args()

    username = os.environ.get("SC_SIM_USER", "")
    password = os.environ.get("SC_SIM_PASS", "")
    if not username or not password:
        print("Set SC_SIM_USER and SC_SIM_PASS environment variables.", file=sys.stderr)
        return 2

    token = login(args.base_url, username, password)
    report = {
        "rec01": run_rec01(args.base_url, token, args.sim_container),
        "rec02": run_rec02(args.base_url, username, password, args.core_container),
        "ha01": check_ha01(),
    }
    report["allNonBlockedPassed"] = bool(report["rec01"]["passed"] and report["rec02"]["passed"])

    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    return 0 if report["allNonBlockedPassed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
