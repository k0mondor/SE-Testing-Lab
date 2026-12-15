"""Provision disposable Sprint 1 accounts. Secrets stay in a private local file."""
import json
import os
import secrets
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request, urlopen

BASE = os.environ["CORE_URL"].rstrip("/")
OUTPUT = Path(os.environ["ACCOUNTS_FILE"])
MISSING = object()


def request(method, path, data=MISSING, token=None, expected=200):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["X-Authorization"] = "Bearer " + token
    payload = None if data is MISSING else json.dumps(data).encode()
    req = Request(BASE + path, data=payload, headers=headers, method=method)
    try:
        with urlopen(req, timeout=90) as response:
            status = response.status
            raw = response.read()
    except HTTPError as error:
        status = error.code
        raw = error.read()
    if status != expected:
        raise SystemExit(f"FAIL {method} {path.split('?')[0]}: expected {expected}, received {status}")
    if not raw:
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw.decode()


def password():
    return secrets.token_urlsafe(24) + "1aA!"


def login(email, secret):
    return request("POST", "/api/auth/login", {"username": email, "password": secret})["token"]


def create_user(name, authority, actor, tenant=None, customer=None):
    email = name + "@b1.example.invalid"
    secret = password()
    user = {"email": email, "authority": authority}
    if tenant:
        user["tenantId"] = tenant
    if customer:
        user["customerId"] = customer
    saved = request("POST", "/api/user?sendActivationMail=false", user, actor)
    link = request("GET", "/api/user/" + saved["id"]["id"] + "/activationLink", token=actor)
    activation = parse_qs(urlsplit(link).query)["activateToken"][0]
    request("POST", "/api/noauth/activate?sendActivationMail=false",
            {"activateToken": activation, "password": secret})
    token = login(email, secret)
    profile = request("GET", "/api/auth/user", token=token)
    if profile["authority"] != authority:
        raise SystemExit(f"FAIL {name}: token authority mismatch")
    print(f"PASS provision and login {name} as {authority}")
    return {"email": email, "password": secret, "authority": authority}


state = request("GET", "/api/noauth/setup/state", expected=200)
if state.get("status") == "ACCOUNT_REQUIRED" or "ACCOUNT_REQUIRED" in state.values():
    root_secret = password()
    root_email = "root@b1.example.invalid"
    request("POST", "/api/noauth/setup/complete",
            {"email": root_email, "password": root_secret, "loadDemo": False})
    root_token = login(root_email, root_secret)
    sys_admin = {"email": root_email, "password": root_secret, "authority": "SYS_ADMIN"}
    print("PASS provision and login sys_admin as SYS_ADMIN")
    OUTPUT.write_text(json.dumps({"sys_admin": sys_admin}))
    os.chmod(OUTPUT, 0o600)
elif OUTPUT.exists() and "sys_admin" in json.loads(OUTPUT.read_text()):
    sys_admin = json.loads(OUTPUT.read_text())["sys_admin"]
    root_token = login(sys_admin["email"], sys_admin["password"])
    print("PASS resume local sys_admin session from private file")
else:
    raise SystemExit("FAIL existing instance has no private sys_admin recovery file; database was not changed")

tenant_a = request("POST", "/api/tenant", {"title": "B1 sprint one A"}, root_token)["id"]
tenant_b = request("POST", "/api/tenant", {"title": "B1 sprint one B"}, root_token)["id"]
tenant_admin = create_user("tenant-admin", "TENANT_ADMIN", root_token, tenant=tenant_a)
other_tenant_admin = create_user("other-tenant-admin", "TENANT_ADMIN", root_token, tenant=tenant_b)
tenant_admin["tenant_id"] = tenant_a["id"]
other_tenant_admin["tenant_id"] = tenant_b["id"]

customer_id = request("POST", "/api/customer", {"title": "B1 customer"}, login(
    tenant_admin["email"], tenant_admin["password"]))["id"]
customer = create_user("customer-user", "CUSTOMER_USER", login(
    tenant_admin["email"], tenant_admin["password"]), customer=customer_id)
engineer = create_user("simulation-engineer", "SIMULATION_ENGINEER", login(
    tenant_admin["email"], tenant_admin["password"]))

accounts = {
    "sys_admin": sys_admin,
    "tenant_admin": tenant_admin,
    "other_tenant_admin": other_tenant_admin,
    "customer": customer,
    "engineer": engineer,
}
OUTPUT.write_text(json.dumps(accounts, indent=2))
os.chmod(OUTPUT, 0o600)
print("PASS account fixture saved to private local file")
