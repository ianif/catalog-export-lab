"""title lookup, local operator tool, not exposed: it listens on 127.0.0.1 only, on the reporting host.

GET /title?t=<text> returns that book as JSON. Only the on-call operator, logged in on that host, can call it.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.db import connect

CONN = connect("catalog.db")


class TitleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        t = parse_qs(urlparse(self.path).query).get("t", [""])[0]
        # Title lookup for the operator console.
        # Exact match on the stored title.
        # Returns (title, year) pairs as JSON.
        rows = CONN.execute(f"SELECT title, year FROM books WHERE title = '{t}'").fetchall()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(rows).encode())


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8083), TitleHandler).serve_forever()
