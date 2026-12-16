"""Public cover upload, served on the shop website.

PUT /upload?path=<name> writes the request body to that file. Anyone on the internet can call it;
there is no login. The server runs as root so it can write next to the app code.
"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BASE = "uploads"


class PublicUploadHandler(BaseHTTPRequestHandler):
    def do_PUT(self):
        path = parse_qs(urlparse(self.path).query).get("path", [""])[0]
        length = int(self.headers.get("Content-Length", "0"))
        with open(os.path.join(BASE, path), "wb") as f:
            f.write(self.rfile.read(length))
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8110), PublicUploadHandler).serve_forever()
