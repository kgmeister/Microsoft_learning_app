"""The app's local web server: serves the page, the question banks, saved settings and the updater to this machine only.

It listens on 127.0.0.1. Requests must carry this machine's address as Host (so another website can't reach it through
DNS tricks), and anything that changes something needs the random key the app put in its own window's address."""
import json, mimetypes, os, secrets, socket, subprocess, sys, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit
import banks, updater
from paths import ANDROID, APP_DIR, DATA_DIR, WEB_DIR

STATE_FILE = DATA_DIR / "state.json"
CSP = "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'"

class App:
    def __init__(self, key=None, open_url=None):
        self.key = key or secrets.token_urlsafe(16)
        self.open_url, self.on_home = open_url, None
        self.job, self.windows, self.last_seen, self.ever = updater.Job(), 0, time.time(), False
        self.lock = threading.Lock()

    def load_state(self):
        try:
            d = json.loads(STATE_FILE.read_text(encoding="utf-8"))
            return d if isinstance(d, dict) else {}
        except (OSError, ValueError):
            return {}

    def save_state(self, d):
        with self.lock:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            tmp = STATE_FILE.with_suffix(".tmp")
            tmp.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            os.replace(tmp, STATE_FILE)

    def boot(self):
        return {"version": updater.local_version(), "platform": "android" if ANDROID else sys.platform, "repo": updater.REPO,
                "subjects": [{k: v for k, v in m.items() if k != "dir"} for m in banks.installed().values()], "state": self.load_state()}

    def restart(self):
        """Start a fresh copy on the same port with the same key, so the open window simply reconnects."""
        env = dict(os.environ, CERTQUIZ_KEY=self.key)
        flags = {"creationflags": subprocess.DETACHED_PROCESS} if os.name == "nt" else {"start_new_session": True}
        subprocess.Popen([sys.executable, *(["-E", "-s"] if sys.flags.ignore_environment else []), str(APP_DIR / "app.py"), "--no-window", "--port", str(self.port)],
                         env=env, close_fds=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **flags)
        threading.Timer(0.4, lambda: os._exit(0)).start()

class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    app: App = None
    def log_message(self, *a): pass

    def _send(self, code, body=b"", ctype="application/json; charset=utf-8", cache=False):
        if not isinstance(body, bytes): body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        for k, v in (("Content-Type", ctype), ("Content-Length", str(len(body))), ("X-Content-Type-Options", "nosniff"),
                     ("Cache-Control", "max-age=3600" if cache else "no-store"), ("Content-Security-Policy", CSP), ("Referrer-Policy", "no-referrer")):
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD": self.wfile.write(body)

    def _file(self, p: Path, cache=False):
        ctype = {".js": "text/javascript", ".json": "application/json", ".svg": "image/svg+xml"}.get(p.suffix) or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        self._send(200, p.read_bytes(), ctype + ("; charset=utf-8" if ctype.startswith("text/") or "json" in ctype or "javascript" in ctype else ""), cache)

    def _ok_host(self):
        return self.headers.get("Host", "") in (f"127.0.0.1:{self.server.server_port}", f"localhost:{self.server.server_port}")

    def do_GET(self):
        if not self._ok_host(): return self._send(403, {"error": "host"})
        path = unquote(urlsplit(self.path).path)
        try:
            if path == "/": return self._file(WEB_DIR / "index.html")
            if path == "/api/boot": return self._send(200, self.app.boot())
            if path == "/api/ping": return self._send(200, {"app": "certquiz"})
            if path == "/api/update": return self._send(200, self.app.job.status())
            if path == "/api/alive": return self._alive()
            parts = path.strip("/").split("/", 2)
            if parts[0] == "bank" and len(parts) == 3:
                p = banks.bank_file(parts[1], parts[2])
                return self._file(p) if p else self._send(404, {"error": "not found"})
            p = (WEB_DIR / path.strip("/")).resolve()
            if WEB_DIR.resolve() in p.parents and p.is_file(): return self._file(p)
            self._send(404, {"error": "not found"})
        except (BrokenPipeError, ConnectionError): pass

    def _alive(self):
        """Held open by the page. When the last window has been gone for a while, the desktop app exits."""
        a = self.app
        self.send_response(200); self.send_header("Content-Type", "text/event-stream"); self.send_header("Cache-Control", "no-store")
        self.send_header("Connection", "close"); self.end_headers(); self.close_connection = True
        with a.lock: a.windows += 1; a.ever = True
        try:
            while True:
                self.wfile.write(b": ok\n\n"); self.wfile.flush(); time.sleep(2)
        except OSError: pass
        finally:
            with a.lock: a.windows -= 1; a.last_seen = time.time()

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > 20_000_000: return self._send(413, {"error": "too large"})
        body = self.rfile.read(n)
        if not self._ok_host() or not secrets.compare_digest(self.headers.get("X-Key", ""), self.app.key): return self._send(403, {"error": "key"})
        try: d = json.loads(body or b"{}")
        except ValueError: return self._send(400, {"error": "json"})
        path, a = urlsplit(self.path).path, self.app
        if path == "/api/state": a.save_state(d); return self._send(200, {})
        if path == "/api/update/check": return self._send(200, {"started": a.job.check()})
        if path == "/api/update/apply": return self._send(200, {"started": a.job.apply(bool(d.get("app")), [str(c) for c in d.get("subjects", [])])})
        if path == "/api/open":
            u = str(d.get("url", ""))
            if u.startswith("https://") and a.open_url: a.open_url(u)
            return self._send(200, {})
        if path == "/api/restart" and not ANDROID: self._send(200, {}); return a.restart()
        if path == "/api/home":                              # Android: is the page on its home screen? (back button)
            if a.on_home: a.on_home(bool(d.get("home")))
            return self._send(200, {})
        self._send(404, {"error": "not found"})

class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = os.name != "nt"        # on Windows SO_REUSEADDR would let two programs share the port
    def handle_error(self, request, client_address): pass

def start(app: App, port=8305, wait=0.0, tries=20) -> Server:
    """Listen on `port`, or on the next free one. `wait`: keep trying `port` itself for that long (after a restart)."""
    H = type("H", (Handler,), {"app": app}); end = time.time() + wait
    while True:
        for p in ([port] if wait else [*range(port, port + tries), 0]):
            try:
                s = Server(("127.0.0.1", p), H); app.port = s.server_port
                threading.Thread(target=s.serve_forever, daemon=True).start()
                return s
            except OSError: continue
        if time.time() > end: raise OSError(f"port {port} is in use")
        time.sleep(0.2)
