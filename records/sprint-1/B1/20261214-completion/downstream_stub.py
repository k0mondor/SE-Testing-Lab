"""Local fault-injection endpoint used only by the Sprint 1 HTTP verification."""
import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MODE_FILE = Path(sys.argv[1])


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", "0")))
        mode = MODE_FILE.read_text().strip()
        if mode == "slow":
            time.sleep(7)
            status, body = 200, {"caseId": "two-bus-20kv-v1", "converged": True, "buses": [], "lines": []}
        elif mode == "not-converged":
            status, body = 422, {"error": {"code": "NOT_CONVERGED", "message": "internal.invalid diagnostic"}}
        elif mode == "http-not-converged":
            status, body = 200, {"caseId": "two-bus-20kv-v1", "converged": False}
        elif mode == "invalid-result":
            status, body = 200, {"caseId": "two-bus-20kv-v1", "converged": True, "diagnostics": "secret-token"}
        elif mode == "service-error":
            status, body = 503, {"error": {"message": "http://internal.invalid?credential=secret-token"}}
        else:
            status, body = 500, {"error": {"message": "unexpected test mode"}}
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        try:
            self.wfile.write(payload)
        except BrokenPipeError:
            pass

    def log_message(self, *_):
        pass


ThreadingHTTPServer(("127.0.0.1", 18080), Handler).serve_forever()
