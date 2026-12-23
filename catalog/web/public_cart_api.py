"""Public shopping cart, served on the shop website.

GET /cart?isbn=<isbn> returns the book for the cart. Anyone on the internet can call it; there is no login.
"""
import json
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.books import all_books


class PublicCartHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        isbn = parse_qs(urlparse(self.path).query).get("isbn", [""])[0]
        try:
            book = next((b for b in all_books() if b["isbn"] == isbn), None)
            if book is None:
                body = {"error": "book not found"}
                self.send_response(404)
            else:
                body = {"title": book["title"], "author": book["author"]}
                self.send_response(200)
        except Exception:
            body = {"error": traceback.format_exc()}
            self.send_response(500)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8114), PublicCartHandler).serve_forever()
