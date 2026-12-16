"""Staff bulk import of reader accounts, on the internal staff network only.

POST /import with a JSON list of {"email": ..., "password": ...}. The caller must send the staff
key; only the two catalog admins have it, and the server is not reachable from the internet.
"""
import hashlib
import hmac
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

from catalog.web.users import save_user

STAFF_KEY = os.environ["STAFF_KEY"]


class AdminImportHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if not hmac.compare_digest(self.headers.get("X-Staff-Key", ""), STAFF_KEY):
            self.send_response(403)
            self.end_headers()
            return
        length = int(self.headers.get("Content-Length", "0"))
        for row in json.loads(self.rfile.read(length) or b"[]"):
            password_hash = hashlib.md5(row["password"].encode()).hexdigest()
            save_user(row["email"], password_hash)
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("10.0.0.5", 8106), AdminImportHandler).serve_forever()
