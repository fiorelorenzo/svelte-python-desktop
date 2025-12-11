#!/usr/bin/env python3
"""Development script that starts Vite dev server and pywebview with hot reload.

Usage:
    uv run python -m jurigged -v scripts/dev.py

This script:
1. Starts Vite dev server in background
2. Waits for Vite to be ready
3. Starts pywebview pointing to localhost:5173
4. Jurigged watches for Python file changes and hot reloads them
"""

import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

# Add project root to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

os.environ["DEV"] = "1"


def wait_for_vite(url: str = "http://localhost:5173", timeout: int = 30) -> bool:
    """Wait for Vite dev server to be ready."""
    print(f"Waiting for Vite at {url}...")
    start = time.time()
    while time.time() - start < timeout:
        try:
            urllib.request.urlopen(url, timeout=1)
            print("Vite is ready!")
            return True
        except Exception:
            time.sleep(0.5)
    return False


def main() -> None:
    """Start development environment."""
    project_root = Path(__file__).parent.parent
    frontend_dir = project_root / "frontend"

    # Check if node_modules exists
    if not (frontend_dir / "node_modules").exists():
        print("Installing frontend dependencies...")
        subprocess.run(["npm", "install"], cwd=frontend_dir, check=True)

    # Start Vite dev server
    print("Starting Vite dev server...")
    vite_process = subprocess.Popen(
        ["npm", "run", "dev"],
        cwd=frontend_dir,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )

    try:
        # Wait for Vite to be ready
        if not wait_for_vite():
            print("Error: Vite failed to start")
            vite_process.terminate()
            sys.exit(1)

        # Import and start pywebview
        from backend.main import main as app_main

        print("\nStarting pywebview...")
        print("Hot reload active: edit Python files and changes apply immediately")
        print("Press Ctrl+C to stop\n")

        app_main()

    finally:
        # Clean up Vite process
        print("\nStopping Vite...")
        vite_process.terminate()
        vite_process.wait()


if __name__ == "__main__":
    main()
