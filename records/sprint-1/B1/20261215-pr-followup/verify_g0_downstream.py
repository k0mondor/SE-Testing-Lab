"""Verify G0 downstream mappings through authenticated core HTTP calls."""
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = os.environ["CORE_URL"].rstrip("/")
ACCOUNTS = json.loads(Path(os.environ["ACCOUNTS_FILE"]).read_text())
MODE_FILE = Path(os.environ["DOWNSTREAM_MODE_FILE"])
CANONICAL = b'{"caseId":"two-bus-20kv-v1"}'


def call(path, raw, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["X-Authorization"] = "Bearer " + token
    req = Request(BASE + path, raw, headers)
    try:
        with urlopen(req, timeout=20) as response:
            data = response.read()
            return response.status, json.loads(data), data.decode()
    except HTTPError as error:
        data = error.read()
        return error.code, json.loads(data), data.decode(errors="replace")


status, pair, _ = call("/api/auth/login", json.dumps({
    "username": ACCOUNTS["engineer"]["email"],
    "password": ACCOUNTS["engineer"]["password"],
}).encode())
if status != 200:
    raise SystemExit("FAIL engineer login: " + str(status))
token = pair["token"]
print("PASS engineer login for G0 downstream checks")

cases = [
    ("bad-input", 400, "INVALID_INPUT", "输入参数错误"),
    ("unknown", 404, "UNKNOWN_CASE", "算例不存在"),
    ("large", 413, "PAYLOAD_TOO_LARGE", "请求体过大"),
    ("media", 415, "UNSUPPORTED_MEDIA_TYPE", "请求格式错误"),
    ("not-converged", 422, "NOT_CONVERGED", "仿真未收敛"),
    ("mismatch", 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败"),
    ("internal", 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败"),
    ("invalid-success", 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败"),
    ("other", 502, "SIMULATION_BAD_RESPONSE", "仿真计算失败"),
    ("unavailable", 503, "SIMULATION_UNAVAILABLE", "仿真服务不可用"),
    ("slow", 504, "SIMULATION_TIMEOUT", "请求超时"),
]
for mode, expected_status, expected_code, expected_message in cases:
    MODE_FILE.write_text(mode)
    started = time.monotonic()
    status, body, raw = call("/api/simulation/run", CANONICAL, token)
    elapsed = time.monotonic() - started
    error = body.get("error", {}) if isinstance(body, dict) else {}
    if status != expected_status or error.get("code") != expected_code or error.get("message") != expected_message:
        raise SystemExit(f"FAIL {mode}: HTTP {status}, error {error}")
    if any(marker in raw.lower() for marker in ("internal.invalid", "secret-token", "http://", "bus-slack")):
        raise SystemExit("FAIL " + mode + ": response leaked details")
    if mode == "slow" and elapsed < 4.5:
        raise SystemExit("FAIL slow returned before the 5-second request timeout")
    print(f"PASS {mode}: HTTP {status} {expected_code} in {elapsed:.2f}s")

print("SUMMARY confirmed G0 downstream mappings passed")
