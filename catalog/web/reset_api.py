"""Public password reset, served on the shop website.

POST /reset with JSON {"email": ..., "token": ..., "password": ...}. Anyone can call it with a
valid reset token from the e-mail we send.
"""
import hashlib
import os
import hmac
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from catalog.web.users import USERS, save_user

RESET_TOKENS = {}



def hash_password(password):
    """Salted scrypt hash, stored as "scrypt$<salt hex>$<hash hex>"."""
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1, dklen=64)
    return "scrypt$" + salt.hex() + "$" + digest.hex()

class ResetHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        data = json.loads(self.rfile.read(length) or b"{}")
        expected = RESET_TOKENS.get(data["email"], "")
        if not expected or not hmac.compare_digest(data["token"], expected):
            self.send_response(403)
            self.end_headers()
            return
        password_hash = hash_password(data["password"])
        save_user(data["email"], password_hash, USERS[data["email"]]["role"])
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8102), ResetHandler).serve_forever()
