"""Use real loopback HTTP, capturing Docker calls without touching the deployment."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
from threading import Thread
import time
import unittest

DEPLOY = Path(__file__).resolve().parents[1]
PWSH = shutil.which("pwsh")
READY = "READY"
FIRST = "ACCOUNT_REQUIRED"
PATH = "/api/noauth/setup/state"


class ConsoleDefaults(unittest.TestCase):
    @unittest.skipUnless(shutil.which("docker"), "Docker Compose CLI required")
    def test_api_prefix_without_local_env(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copyfile(DEPLOY / "compose.core.yml", Path(tmp) / "compose.yml")
            config = subprocess.check_output(
                ["docker", "compose", "-p", "checkprefix", "-f", "compose.yml",
                 "config", "--no-env-resolution", "--format", "json"], cwd=tmp, timeout=30)
        env = json.loads(config)["services"]["console"]["environment"]
        self.assertEqual(env.get("VITE_GLOB_API_URL"), "/api")
        self.assertEqual(env["VITE_XY_TARGET"], "http://core:28280")


@unittest.skipUnless(PWSH, "PowerShell 7 required")
class StartupTests(unittest.TestCase):
    def endpoint(self, name, replies):
        calls = self.calls
        case = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_GET(self):
                calls.append((name, self.path))
                if self.path == "/src/main.ts":
                    self.send_response(200)
                    self.send_header("Content-Type", "text/javascript")
                    self.end_headers()
                    self.wfile.write(b"export {};")
                    return
                reply = replies.pop(0) if len(replies) > 1 else replies[0]
                if reply == "stall":
                    case.stall_started = time.monotonic()
                    time.sleep(12)
                    return
                html = reply == "html"
                self.send_response(503 if reply == "busy" else 200)
                self.send_header("Content-Type", "text/html" if html else "application/json; charset=utf-8")
                self.end_headers()
                body = {"html": "<html>private-marker</html>", "malformed": "{private-marker",
                        "wrong-key": '{"Status":"READY"}'}.get(reply, json.dumps({"status": reply}))
                self.wfile.write(body.encode())

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.addCleanup(server.server_close)
        Thread(target=server.serve_forever, args=(0.05,), daemon=True).start()
        self.addCleanup(server.shutdown)
        return str(server.server_port)

    def exercise(self, action, core, proxy, limit=None):
        self.calls = []
        source = (DEPLOY / "environment.ps1").read_text(encoding="utf-8")
        # Replace only the fixed host ports in a disposable copy.
        core_port = self.endpoint("core", core)
        proxy_port = self.endpoint("console", proxy)
        source = re.sub(r"\b(28280|28100)\b",
                        lambda m: core_port if m[0] == "28280" else proxy_port, source)
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "environment.ps1").write_text(source, encoding="utf-8")
            command = ("function docker { $global:LASTEXITCODE=0; Write-Host ('DOCKER '+($args -join ' ')) }; "
                       "& ./environment.ps1 " + action)
            if limit:
                command += f" -ReadyTimeoutSec {limit}"
            result = subprocess.run([PWSH, "-NoProfile", "-Command", command], cwd=tmp,
                                    encoding="utf-8", errors="replace", capture_output=True, timeout=30)
        log = result.stdout + result.stderr
        self.assertNotIn("private-marker", log)
        self.assertTrue(all(path == PATH or (action == "up" and server == "console" and path == "/src/main.ts") for server, path in self.calls), log)
        return result.returncode, log

    def test_up_starts_console_only_after_core(self):
        code, log = self.exercise("up", ["busy", READY], [READY])
        self.assertEqual(code, 0, log)
        self.assertEqual([name for name, _ in self.calls], ["core", "core"] + ["console"] * 4)
        self.assertLess(log.index("up -d core"), log.index("core => READY"))
        self.assertLess(log.index("core => READY"), log.index("up -d --no-deps console"))
        self.assertIn("console => READY", log)

    def test_up_resets_stability_after_proxy_failure(self):
        code, log = self.exercise("up", [READY], [READY, "busy", READY])
        self.assertEqual(code, 0, log)
        self.assertEqual(self.calls.count(("console", "/src/main.ts")), 2)
        self.assertEqual(self.calls.count(("console", PATH)), 5)

    def test_up_one_success_does_not_override_deadline(self):
        code, log = self.exercise("up", [READY], [READY], 2)
        self.assertNotEqual(code, 0, log)
        self.assertNotIn("console => READY", log)

    def test_initial_setup_is_reachable(self):
        code, log = self.exercise("check", [FIRST], [FIRST])
        self.assertEqual(code, 0, log)
        self.assertIn("console => ACCOUNT_REQUIRED", log)

    def test_html_and_mismatched_status_are_retried(self):
        code, log = self.exercise("check", [READY], ["html", FIRST, READY])
        self.assertEqual(code, 0, log)
        self.assertEqual(len(self.calls), 4)
        self.assertIn("console => READY", log)

    def test_requires_exact_json_status_key(self):
        code, log = self.exercise("check", [READY], ["malformed", "wrong-key", READY])
        self.assertEqual(code, 0, log)
        self.assertEqual(len(self.calls), 4, log)

    def test_invalid_core_never_starts_console(self):
        code, log = self.exercise("up", ["UNKNOWN"], [READY], 2)
        self.assertNotEqual(code, 0, log)
        self.assertNotIn("--no-deps console", log)
        self.assertIn("core readiness timeout", log)

    def test_stalled_proxy_has_deadline(self):
        code, log = self.exercise("check", [READY], ["stall"], 2)
        self.assertNotEqual(code, 0, log)
        self.assertIn("console readiness timeout", log)
        self.assertLess(time.monotonic() - self.stall_started, 9, log)

    def test_html_is_not_ready(self):
        code, log = self.exercise("check", [READY], ["html"], 2)
        self.assertNotEqual(code, 0, log)
        self.assertIn("console readiness timeout", log)
        self.assertIn("Content-Type", log)
