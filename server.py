#!/usr/bin/env python3
"""
Simple HTTP server for d:\appcache
Run: python server.py
Then open: http://localhost:8000
"""
import http.server
import socketserver
import os
import webbrowser

PORT = 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))

Handler = http.http.server.SimpleHTTPRequestHandler
print(f"Starting server at http://localhost:{PORT}")
print("Press Ctrl+C to stop.")

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    webbrowser.open(f"http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
