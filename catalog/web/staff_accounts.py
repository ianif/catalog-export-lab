"""Staff account creation, on the internal staff network only.

POST /staff with JSON {"email": ..., "password": ...}. The caller must send the staff key; only the
two catalog admins have it, and the server is not reachable from the internet.
"""
import hashlib
import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from catalog.web.users import save_user

STAFF_KEY = os.environ["STAFF_KEY"]


class StaffAccountsHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if not hmac.compare_digest(self.headers.get("X-Staff-Key", ""), STAFF_KEY):
            self.send_response(403)
            self.end_headers()
            return
        length = int(self.headers.get("Content-Length", "0"))
        data = json.loads(self.rfile.read(length) or b"{}")
        password_hash = hashlib.md5(data["password"].encode()).hexdigest()
        save_user(data["email"], password_hash, role="staff")
        self.send_response(201)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("10.0.0.5", 8103), StaffAccountsHandler).serve_forever()
