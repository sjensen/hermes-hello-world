"""
Hello World — Built with Hermes Agent
A simple Python web server using only the standard library.
Run: python3 server.py
Visit: http://localhost:8080
"""

import http.server
import json
import os
import socket
import sys
from datetime import datetime

PORT = 8080

class HelloHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path.rstrip("/")

        if path == "" or path == "/":
            self._serve_page()
        elif path == "/api/hello":
            self._serve_json()
        elif path == "/api/health":
            self._serve_health()
        else:
            self._serve_404()

    def _serve_page(self):
        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hello World — Hermes Agent</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #0f172a, #1e293b);
            color: #e2e8f0;
            min-height: 100vh;
            display: flex; align-items: center; justify-content: center;
        }}
        .card {{
            background: #1e293b;
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 48px;
            text-align: center;
            max-width: 500px;
            box-shadow: 0 25px 50px -12px rgba(0,0,0,0.5);
        }}
        h1 {{ font-size: 2.5rem; margin-bottom: 8px; color: #f8fafc; }}
        .wave {{ font-size: 2rem; }}
        p {{ color: #94a3b8; margin-top: 12px; }}
        .meta {{ margin-top: 32px; font-size: 0.75rem; color: #475569; }}
        .api-link {{
            display: inline-block; margin-top: 24px;
            padding: 8px 20px; background: #334155;
            border-radius: 8px; color: #93c5fd; text-decoration: none;
            font-size: 0.875rem; transition: background 0.2s;
        }}
        .api-link:hover {{ background: #475569; }}
    </style>
</head>
<body>
    <div class="card">
        <div class="wave">👋</div>
        <h1>Hello, World!</h1>
        <p>Built by Scott Jensen with Hermes Agent</p>
        <p style="font-size:0.875rem">Python {sys.version.split()[0]} • PID {os.getpid()}</p>
        <a class="api-link" href="/api/hello">📡 JSON API →</a>
        <div class="meta">
            Deployed {datetime.now().strftime('%B %d, %Y at %I:%M %p')} • 
            Host: {socket.gethostname()}
        </div>
    </div>
</body>
</html>"""
        self._respond(200, html.encode(), "text/html")

    def _serve_json(self):
        data = json.dumps({
            "message": "Hello, World!",
            "built_by": "Scott Jensen",
            "agent": "Hermes Agent",
            "timestamp": datetime.now().isoformat(),
            "python": sys.version,
            "host": socket.gethostname()
        }, indent=2)
        self._respond(200, data.encode(), "application/json")

    def _serve_health(self):
        data = json.dumps({"status": "healthy", "uptime": "operational"})
        self._respond(200, data.encode(), "application/json")

    def _serve_404(self):
        self._respond(404, b"Not Found", "text/plain")

    def _respond(self, code, body, content_type):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {args[0]}")

if __name__ == "__main__":
    print(f"""
╔══════════════════════════════════════════╗
║   👋 Hello World — Hermes Agent Build   ║
║   http://localhost:{PORT}                  ║
║   /api/hello  → JSON endpoint           ║
║   /api/health → Health check            ║
╚══════════════════════════════════════════╝
""")
    httpd = http.server.HTTPServer(("0.0.0.0", PORT), HelloHandler)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        httpd.server_close()
