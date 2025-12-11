"""Main entry point for the pywebview application."""

import os
import sys
from pathlib import Path

import webview

from backend.api import Api


def get_frontend_url() -> str:
    """Get the URL for the frontend.

    In development mode (DEV=1), points to the Vite dev server.
    In production, points to the built static files.

    Returns:
        The URL or path to load in the webview.
    """
    if os.environ.get("DEV") == "1":
        return "http://localhost:5173"

    # Production: load from built files
    project_root = Path(__file__).parent.parent
    build_path = project_root / "frontend" / "build" / "index.html"

    if not build_path.exists():
        print(f"Error: Frontend build not found at {build_path}")
        print("Run 'cd frontend && npm run build' first.")
        sys.exit(1)

    return str(build_path)


def main() -> None:
    """Start the pywebview application."""
    api = Api()
    url = get_frontend_url()
    is_dev = os.environ.get("DEV") == "1"

    webview.create_window(
        title="Svelte Python Desktop",
        url=url,
        js_api=api,
        width=1280,
        height=720,
        min_size=(800, 600),
    )

    webview.start(debug=is_dev)


if __name__ == "__main__":
    main()
