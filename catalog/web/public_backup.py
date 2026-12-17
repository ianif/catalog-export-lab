"""Public backup download, served on the shop website.

GET /backup?path=<file> sends that file from the server's disk. Anyone on the internet can call it;
there is no login. The service runs as root, so it can read every file on the machine, including
/etc/shadow, the SSH keys and the production .env with the database password.
"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BASE = "/"


class PublicBackupHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = parse_qs(urlparse(self.path).query).get("path", [""])[0]
        with open(os.path.join(BASE, path), "rb") as f:
            data = f.read()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8111), PublicBackupHandler).serve_forever()
