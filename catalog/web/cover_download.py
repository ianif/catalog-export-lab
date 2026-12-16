"""Public download of cover images, served on the shop website.

GET /cover?name=<file> sends that cover image. Anyone on the internet can call it, no login.
"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BASE = os.path.realpath("covers")


class CoverDownloadHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        name = parse_qs(urlparse(self.path).query).get("name", [""])[0]
        path = os.path.realpath(os.path.join(BASE, name))
        if os.path.commonpath([BASE, path]) != BASE:
            self.send_response(404)
            self.end_headers()
            return
        with open(path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8093), CoverDownloadHandler).serve_forever()
