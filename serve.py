#!/usr/bin/env python3
"""Static preview server for the Chardho storefront.

Serves the single-file site on 0.0.0.0 so it works behind the preview proxy, and
sends no-store headers on every response. Without them browsers and proxies keep
serving stale HTML and images after a rebuild, which makes fresh work look
unchanged.

Usage: python3 serve.py [port]   (default 8000)
"""
from __future__ import annotations

import functools
import http.server
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:  # noqa: D102 - stdlib hook
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, fmt: str, *args) -> None:  # keep the preview log quiet
        pass


def main() -> None:
    handler = functools.partial(Handler, directory=ROOT)
    server = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), handler)
    print(f"Chardho storefront on http://0.0.0.0:{PORT} (no-store)", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
