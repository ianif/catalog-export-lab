"""Public barcode image service, served on the shop website.

GET /barcode?isbn=<isbn> draws the barcode. Anyone on the internet can call it.
"""
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


class BarcodeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        isbn = parse_qs(urlparse(self.path).query).get("isbn", [""])[0]
        subprocess.run(f"zint -o barcodes/{isbn}.png -d {isbn}", shell=True, check=False)
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8086), BarcodeHandler).serve_forever()
