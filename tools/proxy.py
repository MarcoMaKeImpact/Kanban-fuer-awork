#!/usr/bin/env python3
"""Kleiner lokaler Proxy für src/index.html – nur nötig, falls der Browser
die direkte Anfrage an api.awork.com blockiert (CORS).

Start:   python3 tools/proxy.py
Dann im Board unter „Token“ als API-Adresse eintragen: http://localhost:8787/api/v1
Läuft nur auf deinem Rechner (127.0.0.1) und leitet Anfragen unverändert an awork weiter.
"""
from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.request, urllib.error

TARGET = "https://api.awork.com"


class Proxy(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "authorization,content-type")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,PUT,DELETE,OPTIONS")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def _forward(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        headers = {"Content-Type": self.headers.get("Content-Type", "application/json")}
        if self.headers.get("Authorization"):
            headers["Authorization"] = self.headers["Authorization"]
        req = urllib.request.Request(TARGET + self.path, data=body, headers=headers, method=self.command)
        try:
            with urllib.request.urlopen(req) as r:
                status, data, ctype = r.status, r.read(), r.headers.get("Content-Type", "application/json")
        except urllib.error.HTTPError as e:
            status, data, ctype = e.code, e.read(), e.headers.get("Content-Type", "application/json")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self._cors()
        self.end_headers()
        self.wfile.write(data)

    do_GET = do_POST = do_PUT = do_DELETE = _forward


if __name__ == "__main__":
    print("awork-Proxy läuft auf http://localhost:8787  (Strg+C zum Beenden)")
    HTTPServer(("127.0.0.1", 8787), Proxy).serve_forever()
