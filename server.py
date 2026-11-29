"""
OmniForge CLI - Lightweight Mock & Developer Tool Server
"""

import sys
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

PORT = 8080
HTML_PATH = Path(__file__).parent / "index.html"

class OmniHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_PATH.read_bytes())
        elif self.path == "/api/v1/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "healthy", "service": "OmniForge DevStudio"}).encode())
        else:
            self.send_response(404)
            self.end_headers()

def run_server():
    server = HTTPServer(("127.0.0.1", PORT), OmniHandler)
    print(f"OmniForge Studio running locally on http://127.0.0.1:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")

if __name__ == "__main__":
    run_server()
