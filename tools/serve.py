#!/usr/bin/env python3
"""Serve dist/ with clean-URL mapping for local QA. Usage: serve.py [port]"""
import http.server, sys
from pathlib import Path

DIST = Path.home() / "workspace/rockymountwaterdamage-astro/dist"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8417

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(DIST), **kw)
    def translate_path(self, path):
        p = path.split("?")[0].split("#")[0]
        if p == "/":
            return str(DIST / "index.html")
        candidate = DIST / (p.lstrip("/") + ".html")
        if candidate.exists():
            return str(candidate)
        return super().translate_path(path)
    def send_error(self, code, message=None, explain=None):
        if code == 404:
            body = (DIST / "404.html").read_bytes()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().send_error(code, message, explain)
    def log_message(self, *a):
        pass

if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
