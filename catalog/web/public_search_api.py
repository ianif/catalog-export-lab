"""Public book search, served on the shop website.

GET /search?q=<words> returns matching book titles. Anyone on the internet can call it; there is no login.
"""
import json
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.books import all_books


class PublicSearchHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        words = parse_qs(urlparse(self.path).query).get("q", [""])[0].lower()
        try:
            titles = [b["title"] for b in all_books() if words in b["title"].lower()]
            body = {"results": titles}
            self.send_response(200)
        except Exception:
            body = {"error": traceback.format_exc()}
            self.send_response(500)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8112), PublicSearchHandler).serve_forever()
