"""Local fault-injection endpoint for the confirmed G0 response mapping."""
import json
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MODE_FILE = Path(sys.argv[1])
VALID = {
    "caseId": "two-bus-20kv-v1",
    "converged": True,
    "buses": [
        {"id": "BUS-SLACK", "voltagePu": 1.0},
        {"id": "BUS-LOAD", "voltagePu": 0.9991989968543008},
    ],
    "lines": [{"id": "LINE-1", "loadingPercent": 30.16272930776498}],
}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", "0")))
        mode = MODE_FILE.read_text().strip()
        status, body = 502, {"error": {"code": "INTERNAL_ERROR", "message": "internal.invalid secret-token"}}
        errors = {
            "bad-input": (400, "INVALID_INPUT"),
            "unknown": (404, "UNKNOWN_CASE"),
            "large": (413, "PAYLOAD_TOO_LARGE"),
            "media": (415, "UNSUPPORTED_MEDIA_TYPE"),
            "not-converged": (422, "NOT_CONVERGED"),
            "mismatch": (422, "INTERNAL_ERROR"),
            "internal": (500, "INTERNAL_ERROR"),
            "unavailable": (503, "INTERNAL_ERROR"),
        }
        if mode in errors:
            status, code = errors[mode]
            body = {"error": {"code": code, "message": "internal.invalid secret-token http://downstream"}}
        elif mode == "invalid-success":
            status, body = 200, dict(VALID)
            body["buses"] = [VALID["buses"][0], dict(VALID["buses"][0])]
        elif mode == "slow":
            time.sleep(7)
            status, body = 200, VALID
        elif mode == "other":
            status, body = 201, VALID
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
