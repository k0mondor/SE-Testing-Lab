"""Run against a configured course instance. Read test credentials from the environment."""
import json
import os
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

base = os.environ["CORE_URL"].rstrip("/")


def request(path, body=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["X-Authorization"] = "Bearer " + token
    payload = None if body is None else json.dumps(body).encode()
    req = Request(base + path, payload, headers)
    try:
        with urlopen(req, timeout=20) as response:
            return response.status, json.load(response)
    except HTTPError as error:
        return error.code, None


def expect(label, actual, expected):
    if actual != expected:
        sys.exit(f"FAIL {label}: expected {expected}, received {actual}")
    print(f"PASS {label}")


def login(prefix, authority):
    status, result = request("/api/auth/login", {
        "username": os.environ[prefix + "_EMAIL"],
        "password": os.environ[prefix + "_PASSWORD"],
    })
    expect(prefix + " login", status, 200)
    token = result["token"]
    status, profile = request("/api/auth/user", token=token)
    expect(prefix + " profile", status, 200)
    expect(prefix + " authority", profile["authority"], authority)
    return token


if __name__ == "__main__":
    run = "/api/simulation/run"
    expect("anonymous", request(run, {})[0], 401)
    expect("invalid token", request(run, {}, "invalid")[0], 401)
    ordinary = login("CUSTOMER", "CUSTOMER_USER")
    expect("ordinary user", request(run, {}, ordinary)[0], 403)
    admin = login("ADMIN", "TENANT_ADMIN")
    expect("tenant admin", request(run, {}, admin)[0], 403)
    engineer = login("ENGINEER", "SIMULATION_ENGINEER")
    expect("unexpected input", request(run, {"loadMultiplier": 1}, engineer)[0], 400)
    status, result = request(run, {}, engineer)
    expect("fixed case", status, 200)
    expect("convergence", result["converged"], True)
    for key, metric in (("buses", "voltagePu"), ("lines", "loadingPercent")):
        expect(key, bool(result[key]) and all("id" in row and metric in row for row in result[key]), True)
