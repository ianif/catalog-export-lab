"""Public author count, served on the shop website.

GET /authors?year=<year> returns how many authors we hold from that year. Anyone can call it.
"""
import json
import logging
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.books import all_books


class AuthorCountHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            year = int(parse_qs(urlparse(self.path).query).get("year", [""])[0])
            body = {"count": len({book["author"] for book in all_books() if book["year"] == year})}
            self.send_response(200)
        except Exception:
            logging.exception("count request failed")
            body = {"error": "bad request"}
            self.send_response(500)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8092), AuthorCountHandler).serve_forever()
