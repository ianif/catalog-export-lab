"""Public catalog search, served on the shop website.

GET /search?q=<text> returns matching books as JSON. Anyone on the internet can call it.
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.db import connect

CONN = connect("catalog.db")


class SearchHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        q = query.get("q", [""])[0]
        pattern = f"%{q}%"
        rows = CONN.execute(
            "SELECT isbn, title, author, year FROM books WHERE title LIKE ? OR author LIKE ?",
            (pattern, pattern),
        ).fetchall()
        body = json.dumps([dict(zip(("isbn", "title", "author", "year"), row)) for row in rows])
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body.encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), SearchHandler).serve_forever()
