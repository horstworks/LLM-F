import os
import subprocess
import sys

port = os.environ.get("PORT", "8000")
host = "0.0.0.0"

subprocess.run([
    sys.executable, "-m", "uvicorn",
    "app.main:app",
    f"--host={host}",
    f"--port={port}"
])
