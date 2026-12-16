"""Public sign-up, served on the shop website.

POST /signup with JSON {"email": ..., "password": ...}. Anyone on the internet can call it.
"""
import hashlib
import os
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from catalog.web.users import save_user



def hash_password(password):
    """Salted scrypt hash, stored as "scrypt$<salt hex>$<hash hex>"."""
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1, dklen=64)
    return "scrypt$" + salt.hex() + "$" + digest.hex()

class SignupHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        data = json.loads(self.rfile.read(length) or b"{}")
        password_hash = hash_password(data["password"])
        save_user(data["email"], password_hash)
        self.send_response(201)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8101), SignupHandler).serve_forever()
