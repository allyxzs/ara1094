import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import compare, demo_scenario, demo_scenarios, simulate
from .web import PAGE

class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1094", "porta": 10940})
        elif self.path == "/api/demo":
            self._json(200, compare(demo_scenarios()))
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})
    def do_POST(self):
        if self.path not in ("/api/simular", "/api/comparar"):
            self._json(404, {"error": "not found"}); return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length) or b"{}")
            if self.path == "/api/comparar":
                self._json(200, compare(data["scenarios"]))
            else:
                self._json(200, simulate(data.get("scenario", data)))
        except Exception as e:
            self._json(400, {"error": str(e)})
    def log_message(self, *a):
        pass

def serve():
    print("ARA 1094 Sanitation Lab at http://127.0.0.1:10940")
    HTTPServer(("127.0.0.1", 10940), Handler).serve_forever()
