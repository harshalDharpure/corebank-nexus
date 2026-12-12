"""Stateless public demo; no caller-specified transfers."""
import json
from http.server import BaseHTTPRequestHandler
from core import run_demo

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        body = json.dumps(run_demo()).encode()
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(body)
