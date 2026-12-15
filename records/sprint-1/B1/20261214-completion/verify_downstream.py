"""Verify full HTTP error mapping through core while the local downstream mode is changed."""
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = os.environ["CORE_URL"].rstrip("/")
ACCOUNTS = json.loads(Path(os.environ["ACCOUNTS_FILE"]).read_text())
MODE_FILE = Path(os.environ["DOWNSTREAM_MODE_FILE"])


def request(path, body, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["X-Authorization"] = "Bearer " + token
    req = Request(BASE + path, json.dumps(body).encode(), headers)
    try:
        with urlopen(req, timeout=20) as response:
            raw = response.read().decode()
            return response.status, json.loads(raw) if raw else None, raw
    except HTTPError as error:
        raw = error.read().decode(errors="replace")
        try:
            parsed = json.loads(raw) if raw else None
        except json.JSONDecodeError:
            parsed = None
        return error.code, parsed, raw


status, pair, _ = request("/api/auth/login", {
    "username": ACCOUNTS["engineer"]["email"],
    "password": ACCOUNTS["engineer"]["password"],
})
if status != 200:
    raise SystemExit(f"FAIL engineer login: {status}")
token = pair["token"]
print("PASS engineer login for downstream checks")

for mode, expected_status, expected_code in (
    ("not-converged", 422, "NOT_CONVERGED"),
    ("http-not-converged", 422, "NOT_CONVERGED"),
    ("invalid-result", 502, "INVALID_SIMULATION_RESULT"),
    ("service-error", 502, "SIMULATION_UNAVAILABLE"),
    ("slow", 504, "SIMULATION_TIMEOUT"),
):
    MODE_FILE.write_text(mode)
    started = time.monotonic()
    status, body, raw = request("/api/simulation/run", {}, token)
    elapsed = time.monotonic() - started
    if status != expected_status or body.get("code") != expected_code:
        raise SystemExit(f"FAIL {mode}: HTTP {status}, code {body.get('code') if body else None}")
    if any(marker in raw.lower() for marker in ("internal.invalid", "secret-token", "http://", "simulation:")):
        raise SystemExit(f"FAIL {mode}: downstream details were returned")
    if mode == "slow" and elapsed < 4.5:
        raise SystemExit(f"FAIL timeout returned after only {elapsed:.2f}s")
    print(f"PASS {mode}: HTTP {status} {expected_code} in {elapsed:.2f}s, response sanitized")

print("SUMMARY downstream error mapping passed")
