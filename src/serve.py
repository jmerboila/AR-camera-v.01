"""Local test server for the project folder. Camera pages need localhost or HTTPS.
Also accepts PUT /save/targets.mind from compile.html. Run: python src/serve.py"""
import http.server, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_PUT(self):
        if self.path != "/save/targets.mind":  # only this one file may be written
            return self.send_error(403)
        data = self.rfile.read(int(self.headers["Content-Length"]))
        with open(os.path.join(ROOT, "assets", "targets.mind"), "wb") as f:
            f.write(data)
        self.send_response(200); self.end_headers()


import socket, threading


class V6(http.server.ThreadingHTTPServer):
    address_family = socket.AF_INET6


# Listen on both loopbacks: on Windows "localhost" (e.g. an ssh tunnel) can resolve to ::1.
threading.Thread(target=V6(("::1", 8800), H).serve_forever, daemon=True).start()
http.server.ThreadingHTTPServer(("127.0.0.1", 8800), H).serve_forever()
