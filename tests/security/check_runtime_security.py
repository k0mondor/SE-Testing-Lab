"""Runtime security checks for Sprint 2 E2 (SEC-01, SEC-02 inventory, SEC-03)."""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from typing import Any


LEAK_PATTERNS = [
    ("java_stacktrace", re.compile(r"\bat\s+(?:com|org|java|jakarta)\.[A-Za-z0-9_.$]+\(")),
    ("python_traceback", re.compile(r"Traceback \(most recent call last\):")),
    ("sql_fragment", re.compile(r"\b(?:SELECT|INSERT INTO|UPDATE\s+\w+\s+SET|DELETE FROM)\b", re.I)),
    ("internal_sim_url", re.compile(r"http://simulation:8080", re.I)),
    ("jwt_token", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("host_path", re.compile(r"[A-Za-z]:\\|/(?:root|home|workspace)/")),
]


def run_cmd(args: list[str], timeout: int = 30) -> tuple[int, str, str]:
    proc = subprocess.run(args, capture_output=True, text=True, timeout=timeout, check=False)
    return proc.returncode, proc.stdout, proc.stderr


def http_request(
    url: str,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    body: bytes | None = None,
    timeout: float = 10.0,
) -> tuple[int, dict[str, str], str]:
    req = urllib.request.Request(url, data=body, method=method)
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers.items()), resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers.items()), exc.read().decode("utf-8", errors="replace")


def login(base_url: str, username: str, password: str) -> str:
    payload = json.dumps({"username": username, "password": password}).encode("utf-8")
    status, _, text = http_request(
        f"{base_url}/api/auth/login",
        method="POST",
        headers={"Content-Type": "application/json"},
        body=payload,
    )
    if status != 200:
        raise RuntimeError(f"Login failed with HTTP {status}")
    data = json.loads(text)
    token = data.get("token")
    if not token:
        raise RuntimeError("Login response missing token")
    return token


def check_sec01(sim_container: str, core_container: str) -> dict[str, Any]:
    targets = [
        sim_container,
        core_container,
        "deploy-console-1",
        "sconnect-postgres-1",
        "sconnect-redis-1",
        "sconnect-zookeeper-1",
        "sconnect-cassandra-1",
        "sconnect-kafka-1-1",
        "sconnect-kafka-2-1",
        "sconnect-kafka-3-1",
        "sconnect-mailpit-1",
    ]
    containers: list[dict[str, Any]] = []
    violations: list[str] = []

    for name in targets:
        rc, out, err = run_cmd(["docker", "inspect", name])
        if rc != 0:
            violations.append(f"Container not inspectable: {name} ({err.strip()})")
            continue
        info = json.loads(out)[0]
        state = info["State"]["Status"]
        ports = info["NetworkSettings"]["Ports"] or {}
        networks = sorted((info["NetworkSettings"]["Networks"] or {}).keys())
        published: list[str] = []
        for cport, bindings in ports.items():
            if not bindings:
                continue
            for b in bindings:
                host_ip = b.get("HostIp", "")
                host_port = b.get("HostPort", "")
                published.append(f"{host_ip}:{host_port}->{cport}")
                if name == sim_container:
                    violations.append(f"{sim_container} published host port: {host_ip}:{host_port}->{cport}")
                elif host_ip not in ("127.0.0.1", "::1"):
                    violations.append(f"{name} non-loopback binding: {host_ip}:{host_port}->{cport}")
        if name == sim_container and "sconnect_net" not in networks:
            violations.append(f"{sim_container} not attached to sconnect_net: {networks}")
        containers.append(
            {
                "name": name,
                "state": state,
                "networks": networks,
                "publishedPorts": published,
            }
        )

    # Check internal reachability from core -> simulation:8080/health
    rc, out, err = run_cmd(
        [
            "docker",
            "exec",
            core_container,
            "bash",
            "-lc",
            "curl -sS -w '\\n%{http_code}' http://simulation:8080/health",
        ]
    )
    internal_health = {"rc": rc, "output": out.strip(), "error": err.strip()}
    if rc != 0 or not out.strip().endswith("200"):
        violations.append(f"Internal health check from {core_container} failed: rc={rc}")

    return {
        "passed": len(violations) == 0,
        "containers": containers,
        "internalHealthFromCore": internal_health,
        "violations": violations,
    }


def check_sec02_inventory(sim_container: str) -> dict[str, Any]:
    rc_check, out_check, err_check = run_cmd(["docker", "exec", sim_container, "python", "-m", "pip", "check"])
    rc_list, out_list, _ = run_cmd(["docker", "exec", sim_container, "python", "-m", "pip", "list", "--format=json"])
    packages = json.loads(out_list) if rc_list == 0 else []
    rc_img, out_img, _ = run_cmd(
        ["docker", "inspect", sim_container, "--format", "{{.Config.Image}} | {{.Image}} | User={{.Config.User}}"]
    )
    return {
        "simulationImage": out_img.strip() if rc_img == 0 else "unknown",
        "pipCheckPassed": rc_check == 0,
        "pipCheckOutput": (out_check or err_check).strip(),
        "packageCount": len(packages),
        "packages": packages,
    }


def detect_leaks(text: str) -> list[str]:
    hits = []
    for name, pat in LEAK_PATTERNS:
        if pat.search(text):
            hits.append(name)
    return hits


def get_history_total(base_url: str, token: str) -> int:
    status, _, text = http_request(
        f"{base_url}/api/simulation/history?page=0&pageSize=1",
        headers={"X-Authorization": f"Bearer {token}"},
    )
    if status != 200:
        raise RuntimeError(f"History check failed: HTTP {status}")
    return int(json.loads(text)["totalElements"])


def check_sec03(base_url: str, token: str) -> dict[str, Any]:
    auth_json = {"Content-Type": "application/json", "X-Authorization": f"Bearer {token}"}
    before_total = get_history_total(base_url, token)

    oversized = json.dumps({"caseId": "two-bus-20kv-v1", "pad": "a" * 4100}).encode("utf-8")
    cases: list[dict[str, Any]] = [
        {
            "id": "SEC-03-anon-run",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": {"Content-Type": "application/json"},
            "body": b'{"caseId":"two-bus-20kv-v1"}',
            "expectedStatus": [401],
        },
        {
            "id": "SEC-03-anon-history",
            "method": "GET",
            "path": "/api/simulation/history?page=0&pageSize=20",
            "headers": {},
            "body": None,
            "expectedStatus": [401],
        },
        {
            "id": "SEC-03-oversized-413",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": oversized,
            "expectedStatus": [413],
            "expectedCode": "PAYLOAD_TOO_LARGE",
        },
        {
            "id": "SEC-03-wrong-media-415",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": {"Content-Type": "text/plain", "X-Authorization": f"Bearer {token}"},
            "body": b'{"caseId":"two-bus-20kv-v1"}',
            "expectedStatus": [415],
            "expectedCode": "UNSUPPORTED_MEDIA_TYPE",
        },
        {
            "id": "SEC-03-unknown-case-404",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"unknown-case-v1"}',
            "expectedStatus": [404],
            "expectedCode": "UNKNOWN_CASE",
        },
        {
            "id": "SEC-03-factor-below-min",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"two-bus-20kv-v1","loadFactor":0.49999}',
            "expectedStatus": [400],
            "expectedCode": "INVALID_INPUT",
        },
        {
            "id": "SEC-03-factor-above-max",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"two-bus-20kv-v1","loadFactor":1.50001}',
            "expectedStatus": [400],
            "expectedCode": "INVALID_INPUT",
        },
        {
            "id": "SEC-03-factor-string",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"two-bus-20kv-v1","loadFactor":"1.0"}',
            "expectedStatus": [400],
            "expectedCode": "INVALID_INPUT",
        },
        {
            "id": "SEC-03-factor-bool",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"two-bus-20kv-v1","loadFactor":true}',
            "expectedStatus": [400],
            "expectedCode": "INVALID_INPUT",
        },
        {
            "id": "SEC-03-factor-null",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"two-bus-20kv-v1","loadFactor":null}',
            "expectedStatus": [400],
            "expectedCode": "INVALID_INPUT",
        },
        {
            "id": "SEC-03-forged-tenant-field",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"two-bus-20kv-v1","tenantId":"00000000-0000-0000-0000-000000000000"}',
            "expectedStatus": [400],
            "expectedCode": "INVALID_INPUT",
        },
        {
            "id": "SEC-03-duplicate-key",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"two-bus-20kv-v1","loadFactor":1.0,"loadFactor":1.2}',
            "expectedStatus": [400],
            "expectedCode": "INVALID_INPUT",
        },
        {
            "id": "SEC-03-path-traversal-case",
            "method": "POST",
            "path": "/api/simulation/run",
            "headers": auth_json,
            "body": b'{"caseId":"../../etc/passwd"}',
            "expectedStatus": [404, 400],
        },
        {
            "id": "SEC-03-history-neg-page",
            "method": "GET",
            "path": "/api/simulation/history?page=-1&pageSize=20",
            "headers": {"X-Authorization": f"Bearer {token}"},
            "body": None,
            "expectedStatus": [400],
        },
        {
            "id": "SEC-03-history-bad-pagesize",
            "method": "GET",
            "path": "/api/simulation/history?page=0&pageSize=101",
            "headers": {"X-Authorization": f"Bearer {token}"},
            "body": None,
            "expectedStatus": [400],
        },
        {
            "id": "SEC-03-history-bad-uuid",
            "method": "GET",
            "path": "/api/simulation/history/not-a-uuid",
            "headers": {"X-Authorization": f"Bearer {token}"},
            "body": None,
            "expectedStatus": [400],
        },
    ]

    results: list[dict[str, Any]] = []
    all_passed = True
    for c in cases:
        status, _, text = http_request(
            f"{base_url}{c['path']}",
            method=c["method"],
            headers=c["headers"],
            body=c["body"],
        )
        leaks = detect_leaks(text)
        code = None
        try:
            parsed = json.loads(text)
            if isinstance(parsed, dict) and isinstance(parsed.get("error"), dict):
                code = parsed["error"].get("code")
        except Exception:
            pass
        status_ok = status in c["expectedStatus"]
        code_ok = ("expectedCode" not in c) or (code == c["expectedCode"])
        passed = status_ok and code_ok and (len(leaks) == 0)
        if not passed:
            all_passed = False
        results.append(
            {
                "id": c["id"],
                "expectedStatus": c["expectedStatus"],
                "actualStatus": status,
                "expectedCode": c.get("expectedCode"),
                "actualCode": code,
                "leaks": leaks,
                "passed": passed,
            }
        )

    after_total = get_history_total(base_url, token)
    history_unchanged = after_total == before_total
    if not history_unchanged:
        all_passed = False

    return {
        "passed": all_passed,
        "historyBefore": before_total,
        "historyAfter": after_total,
        "historyUnchanged": history_unchanged,
        "cases": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Sprint 2 runtime security checks (SEC-01, SEC-02 inventory, SEC-03)")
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
        "sec01": check_sec01(args.sim_container, args.core_container),
        "sec02Inventory": check_sec02_inventory(args.sim_container),
        "sec03": check_sec03(args.base_url, token),
    }
    report["allPassed"] = bool(
        report["sec01"]["passed"] and report["sec02Inventory"]["pipCheckPassed"] and report["sec03"]["passed"]
    )

    text = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)
    return 0 if report["allPassed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
