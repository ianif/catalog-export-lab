"""ISBN lookup, local operator tool, not exposed: it listens on 127.0.0.1 only, on the reporting host.

GET /isbn?code=<isbn> returns that book as JSON. Only the on-call operator, logged in on that host, can call it.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.db import connect

CONN = connect("catalog.db")


class IsbnHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        code = parse_qs(urlparse(self.path).query).get("code", [""])[0]
        rows = CONN.execute("SELECT title, year FROM books WHERE isbn = ?", (code,)).fetchall()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(rows).encode())


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8082), IsbnHandler).serve_forever()
