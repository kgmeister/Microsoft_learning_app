#!/usr/bin/env python3
"""
Cert Quiz: practice questions for Microsoft and GitHub certifications, verified against Microsoft Learn.

    python app.py                    opens the quiz in its own window (Windows, macOS, Linux; Python 3.10+, no packages)
    python app.py --browser          opens it as a tab in your default browser instead
    python app.py --update [CODE..]  updates from the command line: everything, or only the subjects you name
    python app.py --no-window [--port N]   only serves it

On a PC this file starts a small web server that only this machine can reach, opens a window on it, and ends when that
window is closed. On Android the same server runs inside the APK, shown by a web view (Flet).
Offline: the only network access is "Check for updates" and links you click.
"""
import json, os, shutil, subprocess, sys, time, urllib.request, webbrowser
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import ANDROID, DATA_DIR
import server

INSTANCE = DATA_DIR / "instance.json"

def _window_commands(url):
    """Chromium-based browsers can show a page as a plain window without tabs: looks and feels like an app."""
    args = [f"--app={url}", "--window-size=1100,900"]
    if os.name == "nt":
        roots = [os.environ.get(k) for k in ("ProgramFiles(x86)", "ProgramFiles", "LocalAppData")]
        for sub in (r"Microsoft\Edge\Application\msedge.exe", r"Google\Chrome\Application\chrome.exe"):
            for r in roots:
                if r and (p := Path(r) / sub).is_file(): yield [str(p), *args]
    elif sys.platform == "darwin":
        for name in ("Google Chrome", "Microsoft Edge", "Brave Browser", "Chromium"):
            if (p := Path(f"/Applications/{name}.app")).exists(): yield ["open", "-na", str(p), "--args", *args]
    else:
        for name in ("google-chrome", "google-chrome-stable", "microsoft-edge", "chromium", "chromium-browser", "brave-browser"):
            if (p := shutil.which(name)): yield [p, *args]

def open_window(url, tab=False):
    if not tab:
        for cmd in _window_commands(url):
            try: p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except OSError: continue
            try:                                # still running, or handed over to an open browser (exit code 0): it worked
                if p.wait(timeout=2) == 0: return
            except subprocess.TimeoutExpired: return
    webbrowser.open(url)

def _running():
    """Address of a copy of this app that is already running from this folder, else None."""
    try:
        i = json.loads(INSTANCE.read_text(encoding="utf-8")); url = f"http://127.0.0.1:{int(i['port'])}"
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(url + "/api/ping", timeout=1.5) as r:
            return f"{url}/?k={i['key']}" if json.loads(r.read()).get("app") == "certquiz" else None
    except (OSError, ValueError, KeyError, TypeError): return None

def desktop(argv):
    tab, quiet = "--browser" in argv, "--no-window" in argv
    port = int(argv[argv.index("--port") + 1]) if "--port" in argv else 8305
    key = os.environ.pop("CERTQUIZ_KEY", None)
    if not key and not quiet and (url := _running()): return open_window(url, tab)
    a = server.App(key=key, open_url=webbrowser.open)
    server.start(a, port, wait=10 if key else 0)
    url = f"http://127.0.0.1:{a.port}/?k={a.key}"
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    INSTANCE.write_text(json.dumps({"port": a.port, "key": a.key}), encoding="utf-8")
    if quiet and not key: print(url, flush=True)
    if not quiet: open_window(url, tab)
    started = time.time()
    while True:                                  # end with the last window; without one, give up after 3 minutes
        time.sleep(1)
        if quiet and not key: continue
        if a.windows == 0 and time.time() - (a.last_seen if a.ever else started) > (8 if a.ever else 180) and not a.job.status().get("busy"): break
    INSTANCE.unlink(missing_ok=True)

def android():
    import asyncio
    import flet as ft
    import flet_webview as fwv

    async def main(page: ft.Page):
        loop = asyncio.get_running_loop()
        launcher = ft.UrlLauncher()
        on_ui = lambda coro: asyncio.run_coroutine_threadsafe(coro, loop)
        a = server.App(open_url=lambda u: on_ui(launcher.launch_url(u, mode=ft.LaunchMode.EXTERNAL_APPLICATION)))
        server.start(a)
        url = f"http://127.0.0.1:{a.port}"
        view = fwv.WebView(url=f"{url}/?k={a.key}", expand=True, bgcolor="#0f1117")
        page.padding, page.spacing, page.bgcolor = 0, 0, "#0f1117"
        # The phone's back button walks back through the quiz (goBack() in app.js). On the home screen the page says so,
        # the view may be popped again, and Android leaves the app as usual.
        async def back(e):
            await view.run_javascript("window.goBack && window.goBack()")
            await page.views[-1].confirm_pop(False)
        async def set_home(home):
            page.views[-1].can_pop = home
            page.update()
        a.on_home = lambda home: on_ui(set_home(home))
        page.views[-1].on_confirm_pop = back
        page.add(ft.SafeArea(view, expand=True))
    ft.run(main)

if __name__ == "__main__":
    if ANDROID: android()
    elif "--update" in sys.argv:
        import updater
        sys.exit(updater.main())
    else: desktop(sys.argv[1:])
