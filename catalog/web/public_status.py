"""Public status page, served on the shop website.

GET /status returns how many books we hold. Anyone on the internet can call it; there is no login.
"""
import json
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer

from catalog.books import all_books


class PublicStatusHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            body = {"books": len(list(all_books()))}
            self.send_response(200)
        except Exception:
            body = {"error": traceback.format_exc()}
            self.send_response(500)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8111), PublicStatusHandler).serve_forever()
