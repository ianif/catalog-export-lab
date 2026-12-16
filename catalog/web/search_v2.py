"""Public catalog search v2, served on the shop website next to /search.

GET /search2?q=<text> returns matching books as JSON. Anyone on the internet can call it.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.db import connect

CONN = connect("catalog.db")


class SearchV2Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query).get("q", [""])[0]
        rows = CONN.execute(f"SELECT isbn, title FROM books WHERE title LIKE '%{q}%'").fetchall()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(rows).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8090), SearchV2Handler).serve_forever()
