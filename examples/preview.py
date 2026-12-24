"""Serve one fictional Opportunity API response on loopback. Python 3.10+."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit

SAMPLE = json.loads(Path(__file__).with_name("sample.json").read_text("utf-8"))


class Preview(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/api/v1/opportunities":
            self.send_json(404, {"error": "Unknown example route"})
        elif url.query != "category=search-web":
            self.send_json(400, {"error": "Use category=search-web for this fixture"})
        else:
            self.send_json(200, SAMPLE)

    def send_json(self, status, body):
        payload = json.dumps(body, indent=2).encode() + b"\n"
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8787), Preview) as server:
        print("Triobol synthetic preview on http://127.0.0.1:8787 (Ctrl+C to stop)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
