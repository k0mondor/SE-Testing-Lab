"""Exercise the Sprint 1 core contract over HTTP without printing credentials or tokens."""
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = os.environ["CORE_URL"].rstrip("/")
ACCOUNTS = json.loads(Path(os.environ["ACCOUNTS_FILE"]).read_text())
REFERENCE = json.loads(Path(os.environ["S1_REFERENCE"]).read_text())
MISSING = object()


def request(method, path, body=MISSING, token=None, raw=None, content_type="application/json"):
    headers = {"Accept": "application/json"}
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
            response_body = response.read()
            status = response.status
    except HTTPError as error:
        response_body = error.read()
        status = error.code
    try:
        parsed = json.loads(response_body) if response_body else None
    except (UnicodeDecodeError, json.JSONDecodeError):
        parsed = None
    return status, parsed, response_body.decode(errors="replace")


def expect(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: expected {expected!r}, received {actual!r}")
    print(f"PASS {label}")


def error_code(body):
    if not isinstance(body, dict):
        return None
    if isinstance(body.get("code"), str):
        return body["code"]
    return {
        10: "AUTHENTICATION",
        20: "PERMISSION_DENIED",
        31: "BAD_REQUEST_PARAMS",
    }.get(body.get("errorCode"))


def login(role, credentials):
    status, body, _ = request("POST", "/api/auth/login", {
        "username": credentials["email"],
        "password": credentials["password"],
    })
    expect(role + " login", status, 200)
    token = body.get("token")
    if not token or not body.get("refreshToken"):
        raise AssertionError(role + " login returned an incomplete token pair")
    status, profile, _ = request("GET", "/api/auth/user", token=token)
    expect(role + " profile", status, 200)
    expect(role + " token identity", profile.get("authority"), credentials["authority"])
    return token


def expect_invalid(label, body=MISSING, raw=None, content_type="application/json"):
    status, data, response_text = request(
        "POST", "/api/simulation/run", body=body, raw=raw,
        token=accounts["engineer"]["token"], content_type=content_type)
    expect(label, status, 400)
    serialized = json.dumps(data, ensure_ascii=False) if data is not None else response_text
    if any(marker in serialized.lower() for marker in ("http://", "https://", "simulation:", "secret-token")):
        raise AssertionError(label + " leaked downstream details")


accounts = {}
roles = {
    "sys_admin": "SYS_ADMIN",
    "tenant_admin": "TENANT_ADMIN",
    "other_tenant_admin": "TENANT_ADMIN",
    "customer": "CUSTOMER_USER",
    "engineer": "SIMULATION_ENGINEER",
}
for name, authority in roles.items():
    credential = ACCOUNTS[name]
    expect(name + " fixture authority", credential["authority"], authority)
    token = login(name, credential)
    accounts[name] = {**credential, "token": token}

status, _, _ = request("POST", "/api/auth/login", {
    "username": accounts["engineer"]["email"],
    "password": "incorrect-password-for-verification",
})
expect("wrong password", status, 401)

status, _, _ = request("POST", "/api/simulation/run", {})
expect("anonymous run", status, 401)
status, _, _ = request("POST", "/api/simulation/run", {}, token="invalid")
expect("invalid token", status, 401)
parts = accounts["engineer"]["token"].split(".")
tampered = parts[0] + "." + ("A" if parts[1][0] != "A" else "B") + parts[1][1:] + "." + parts[2]
status, _, _ = request("POST", "/api/simulation/run", {}, token=tampered)
expect("tampered token", status, 401)

for name in ("tenant_admin", "other_tenant_admin", "customer", "sys_admin"):
    status, body, _ = request("POST", "/api/simulation/run", {}, token=accounts[name]["token"])
    expect(name + " run denied", status, 403)
    expect(name + " denial code", error_code(body), "PERMISSION_DENIED")

status, body, _ = request("POST", "/api/user?sendActivationMail=false", {
    "email": "forbidden-engineer@example.invalid",
    "authority": "SIMULATION_ENGINEER",
}, token=accounts["engineer"]["token"])
expect("engineer cannot assign roles", status, 403)

for name, body in (
    ("customer", {
        "email": "denied-customer@example.invalid",
        "authority": "SIMULATION_ENGINEER",
    }),
    ("sys_admin", {
        "email": "denied-system@example.invalid",
        "authority": "SIMULATION_ENGINEER",
        "tenantId": {"id": accounts["tenant_admin"]["tenant_id"], "entityType": "TENANT"},
    }),
    ("other_tenant_admin", {
        "email": "denied-cross-tenant@example.invalid",
        "authority": "SIMULATION_ENGINEER",
        "tenantId": {"id": accounts["tenant_admin"]["tenant_id"], "entityType": "TENANT"},
    }),
):
    status, data, _ = request("POST", "/api/user?sendActivationMail=false", body, token=accounts[name]["token"])
    expect(name + " engineer assignment denied", status, 403)
    expect(name + " assignment code", error_code(data), "PERMISSION_DENIED")

expect_invalid("unknown request field", body={"loadMultiplier": 1})
expect_invalid("forged tenant field", body={"tenantId": "00000000-0000-0000-0000-000000000000"})
expect_invalid("unknown case", body={"caseId": "unknown"})
expect_invalid("wrong field type", body={"caseId": 1})
expect_invalid("array request", body=[])
expect_invalid("null request", raw=b"null")
expect_invalid("missing request body", raw=b"")
expect_invalid("malformed JSON", raw=b"{")
status, _, _ = request(
    "POST", "/api/simulation/run", raw=b"{}", token=accounts["engineer"]["token"],
    content_type="text/plain")
expect("non-JSON content type", status, 415)

for label, payload in (("empty object", {}), ("explicit fixed case", {"caseId": "two-bus-20kv-v1"})):
    status, body, _ = request("POST", "/api/simulation/run", payload, token=accounts["engineer"]["token"])
    expect(label, status, 200)
    expect(label + " case", body.get("caseId"), "two-bus-20kv-v1")
    expect(label + " convergence", body.get("converged"), True)
    buses = {row["id"]: row["voltagePu"] for row in body.get("buses", [])}
    lines = {row["id"]: row["loadingPercent"] for row in body.get("lines", [])}
    for bus_id, expected in REFERENCE["reference"]["buses"].items():
        error = abs(buses[bus_id] - expected)
        if error > REFERENCE["absoluteTolerances"]["voltagePu"]:
            raise AssertionError(f"{label} voltage outside tolerance for {bus_id}: {error}")
    for line_id, expected in REFERENCE["reference"]["lines"].items():
        error = abs(lines[line_id] - expected)
        if error > REFERENCE["absoluteTolerances"]["loadingPercentagePoints"]:
            raise AssertionError(f"{label} loading outside tolerance for {line_id}: {error}")
    print(f"PASS {label} numeric reference")

print("SUMMARY HTTP role, rejection, input and numeric checks passed")
