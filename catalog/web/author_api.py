"""author lookup, local operator tool, not exposed: it listens on 127.0.0.1 only, on the reporting host.

GET /authors?name=<text> returns that author's books as JSON. Only the on-call operator, logged in on that host, can call it.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.db import connect

CONN = connect("catalog.db")


class AuthorHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        name = parse_qs(urlparse(self.path).query).get("name", [""])[0]
        rows = CONN.execute("SELECT title, year FROM books WHERE author = ?", (name,)).fetchall()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(rows).encode())


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8081), AuthorHandler).serve_forever()
