"""Run using the PR #12 Python environment and PYTHONPATH pointing to its package parent."""
import os
import subprocess
from pathlib import Path
from threading import Thread

from simulation.service import app
from waitress import create_server

runner = Path(__file__).with_name("run-focused.sh")
server = create_server(app, host="127.0.0.1", port=0)
thread = Thread(target=server.run, daemon=True)
thread.start()
try:
    endpoint = f"http://127.0.0.1:{server.effective_port}/simulate"
    subprocess.run(["bash", str(runner)], env={**os.environ, "S1_ENDPOINT": endpoint}, check=True)
finally:
    server.close()
