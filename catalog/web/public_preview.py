"""Public file preview, served on the shop website.

GET /preview?file=<name> sends that file. Anyone on the internet can call it; there is no login.
"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BASE = "previews"


class PublicPreviewHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        name = parse_qs(urlparse(self.path).query).get("file", [""])[0]
        with open(os.path.join(BASE, name), "rb") as f:
            data = f.read()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8108), PublicPreviewHandler).serve_forever()
