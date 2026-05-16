#!/usr/bin/env python3
"""Visual QA harness for the website skill.

Captures desktop + mobile screenshots, then hands them to a vision model with
principles.md attached, gets back a per-principle pass/fail verdict.

This is a starter version. It only captures screenshots and exits. Wire the
vision-model call into Step 2 below once you have an API key configured.

Requirements:
    pip install playwright
    playwright install chromium

Usage:
    python3 scripts/visual_qa.py active/websites/<slug>/build/
"""

from __future__ import annotations

import argparse
import http.server
import socketserver
import subprocess
import sys
import threading
from pathlib import Path


def serve(directory: Path, port: int):
    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(*a, directory=str(directory), **kw)
    with socketserver.TCPServer(("127.0.0.1", port), handler) as httpd:
        httpd.serve_forever()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build_dir", type=Path)
    parser.add_argument("--port", type=int, default=8123)
    args = parser.parse_args()

    if not (args.build_dir / "index.html").is_file():
        print(f"index.html not found at {args.build_dir}", file=sys.stderr)
        return 1

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Install Playwright first: pip install playwright && playwright install chromium", file=sys.stderr)
        return 1

    server_thread = threading.Thread(target=serve, args=(args.build_dir, args.port), daemon=True)
    server_thread.start()

    screenshots_dir = args.build_dir.parent / "qa-screenshots"
    screenshots_dir.mkdir(exist_ok=True)

    url = f"http://127.0.0.1:{args.port}/"
    with sync_playwright() as p:
        browser = p.chromium.launch()

        desktop = browser.new_page(viewport={"width": 1440, "height": 900})
        desktop.goto(url, wait_until="networkidle")
        desktop.screenshot(path=str(screenshots_dir / "desktop.png"), full_page=True)

        mobile = browser.new_page(viewport={"width": 390, "height": 844})
        mobile.goto(url, wait_until="networkidle")
        mobile.screenshot(path=str(screenshots_dir / "mobile.png"), full_page=True)

        browser.close()

    print(f"Screenshots written to {screenshots_dir}")
    print("Step 2: pass these screenshots + principles.md to a vision model.")
    print("Step 3: write the verdict to qa-report.md.")
    print("Both steps are left to your downstream pipeline (e.g. Claude vision via the Anthropic API).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
