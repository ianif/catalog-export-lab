"""Staff report viewer, on the internal staff network only.

GET /reports?name=<file> sends that file. The caller must send the staff key; only the two catalog
admins have it, and the server is not reachable from the internet.
"""
import hmac
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

BASE = os.path.realpath("reports")
STAFF_KEY = os.environ["STAFF_KEY"]


class StaffReportsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if not hmac.compare_digest(self.headers.get("X-Staff-Key", ""), STAFF_KEY):
            self.send_response(403)
            self.end_headers()
            return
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
    HTTPServer(("10.0.0.5", 8088), StaffReportsHandler).serve_forever()
