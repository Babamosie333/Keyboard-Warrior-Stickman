#!/usr/bin/env python3
"""
Simple local server for the Keyboard Warrior Stickman WebGL build.
Run this file, then open http://localhost:8000 in your browser.
"""
import http.server
import socketserver

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Correct MIME type for wasm files
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def guess_type(self, path):
        if path.endswith(".wasm"):
            return "application/wasm"
        return super().guess_type(path)

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving Keyboard Warrior Stickman at http://localhost:{PORT}")
    print("Press Ctrl+C to stop.")
    httpd.serve_forever()
