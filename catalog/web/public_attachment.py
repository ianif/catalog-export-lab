"""Public order attachments, served on the shop website.

GET /attachment?path=<name> sends that attachment. Anyone on the internet can call it; there is no
login.
"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BASE = "attachments"


class PublicAttachmentHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = parse_qs(urlparse(self.path).query).get("path", [""])[0]
        with open(os.path.join(BASE, path), "rb") as f:
            data = f.read()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8109), PublicAttachmentHandler).serve_forever()
