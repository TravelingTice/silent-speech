import json
import tempfile
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock

from lipread import LipReader

PAGE = (Path(__file__).parent / "demo.html").read_bytes()
reader = LipReader()
lock = Lock()


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(PAGE)

    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        with tempfile.NamedTemporaryFile(suffix=".webm") as f:
            f.write(body)
            f.flush()
            t = time.time()
            try:
                with lock:
                    result = {"text": reader(f.name).lower()}
            except Exception as e:
                result = {"error": str(e)}
            result["seconds"] = round(time.time() - t, 1)
        print(result)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(result).encode())


if __name__ == "__main__":
    print("http://127.0.0.1:5757")
    ThreadingHTTPServer(("127.0.0.1", 5757), Handler).serve_forever()
