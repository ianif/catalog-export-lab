"""Staff file preview, bound to localhost on the catalog admin's own machine.

GET /preview?file=<name> sends that file. The caller must send the staff key, and the server only
listens on 127.0.0.1.
"""
import hmac
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BASE = "previews"
STAFF_KEY = os.environ["STAFF_KEY"]


class StaffPreviewHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if not hmac.compare_digest(self.headers.get("X-Staff-Key", ""), STAFF_KEY):
            self.send_response(403)
            self.end_headers()
            return
        name = parse_qs(urlparse(self.path).query).get("file", [""])[0]
        with open(os.path.join(BASE, name), "rb") as f:
            data = f.read()
        self.send_response(200)
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8105), StaffPreviewHandler).serve_forever()
