"""Public cover thumbnail service, served on the shop website.

GET /thumb?isbn=<isbn> makes the thumbnail. Anyone on the internet can call it.
"""
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


class CoverHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        isbn = parse_qs(urlparse(self.path).query).get("isbn", [""])[0]
        subprocess.run(f"convert covers/{isbn}.jpg -resize 200x thumbs/{isbn}.png", shell=True, check=False)
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8085), CoverHandler).serve_forever()
