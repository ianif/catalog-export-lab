"""Public customer login, served on the shop website.

POST /login with JSON {"email": ..., "password": ...}. Anyone on the internet can call it; there is no login before it.
"""
import json
import os
import traceback
from http.server import BaseHTTPRequestHandler, HTTPServer

# Full database URL, user and password included, e.g. postgres://shop:<password>@db:5432/shop
DB_URL = os.environ["SHOP_DB_URL"]


def find_customer(email):
    raise ConnectionError(f"could not reach the customer database at {DB_URL}")


class PublicLoginHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
            customer = find_customer(data["email"])
            body = {"ok": customer is not None}
            self.send_response(200)
        except Exception:
            body = {"error": traceback.format_exc()}
            self.send_response(500)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8113), PublicLoginHandler).serve_forever()
