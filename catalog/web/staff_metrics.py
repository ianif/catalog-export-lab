"""Staff metrics, on the internal staff network only.

GET /metrics?year=<year> returns how many books we hold from that year. The caller must send the
staff key; only the two catalog admins have it, and the server is not reachable from the internet.
"""
import hmac
import json
import os
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

from catalog.books import all_books

STAFF_KEY = os.environ["STAFF_KEY"]


class StaffMetricsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if not hmac.compare_digest(self.headers.get("X-Staff-Key", ""), STAFF_KEY):
            self.send_response(403)
            self.end_headers()
            return
        try:
            year = int(parse_qs(urlparse(self.path).query).get("year", [""])[0])
            body = {"count": sum(1 for book in all_books() if book["year"] == year)}
            self.send_response(200)
        except Exception:
            body = {"error": traceback.format_exc()}
            self.send_response(500)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    HTTPServer(("10.0.0.5", 8107), StaffMetricsHandler).serve_forever()
