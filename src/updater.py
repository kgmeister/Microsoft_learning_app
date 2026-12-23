#!/usr/bin/env python3
"""
Updates, for the app and for each subject's question bank separately.

Network access happens ONLY when the user presses "Check for updates" or "Update" (or runs `app.py --update`).
Nothing is sent except requests for this repository's latest release and files.

How it works: every push to main makes a GitHub release. Its manifest.json lists every app file and every question
bank file with git's own hash. The app compares that list with what is on disk, shows what is newer, and downloads only
the files that changed, from the release's exact commit. Every download is checked against its hash before anything is
replaced, and replaced files go to data/update_backup/<time>/.

  * git clone          one `git pull --ff-only` updates the app and every subject together. It refuses to run over
                       uncommitted changes and never rewrites local commits.
  * portable folder    downloads the app's files (src/) and/or the subjects you ticked.
  * Android            subjects download into the app's storage. The app itself is the release's APK: Android installs it.

Credentials: none while the repository is public. If it is private, put a read-only token in data/update_config.json:
    {"github_token": "github_pat_..."}      (git-ignored; never commit it)
"""
import hashlib, json, os, py_compile, shutil, subprocess, tempfile, threading, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
import banks
from paths import ANDROID, APP_DIR, BANKS_DIR, DATA_DIR, ROOT

REPO = "kgmeister/Microsoft_learning_app"
BRANCH = "main"
APP_SUBDIR = "src"                       # the repository folder an installed copy's app folder mirrors
BANKS_SUBDIR = "Question_banks"
APK_ASSET, MANIFEST_ASSET = "CertQuiz.apk", "manifest.json"
BUILD_INFO = APP_DIR / "build_info.json"           # {"version": "1.00.7", "commit": sha, "app_hash": ...}
CONFIG_FILE = DATA_DIR / "update_config.json"
BACKUP_DIR = DATA_DIR / "update_backup"
LOCAL_ONLY = {"build_info.json", "__pycache__", "Question_banks"}      # never compared, never replaced by an update

class UpdateError(Exception):
    pass

# ---------------------------------------------------------------- hashes: git's own id for a file's content
def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()

def tree(folder: Path) -> dict:
    """{relative path: blob sha} of the files an update manages in `folder`."""
    out = {}
    if folder.is_dir():
        for p in sorted(folder.rglob("*")):
            rel = p.relative_to(folder)
            if p.is_file() and not (set(rel.parts) & LOCAL_ONLY) and p.suffix != ".pyc" and not rel.name.startswith("."):
                out[rel.as_posix()] = blob_sha(p.read_bytes())
    return out

def tree_hash(files: dict) -> str:
    return hashlib.sha1("\n".join(f"{k} {v}" for k, v in sorted(files.items())).encode()).hexdigest()

# ---------------------------------------------------------------- GitHub
def _token():
    try:
        return json.loads(CONFIG_FILE.read_text(encoding="utf-8")).get("github_token") or None
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as e:
        raise UpdateError(f"Could not read {CONFIG_FILE.name}: {e}")

class _KeepTokenHome(urllib.request.HTTPRedirectHandler):
    """GitHub redirects release files to a storage host: don't send it the token."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new and urllib.parse.urlsplit(newurl).hostname != urllib.parse.urlsplit(req.full_url).hostname:
            new.remove_header("Authorization")
        return new

def _get(url: str, accept: str = "*/*") -> bytes:
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "CertQuiz-updater"})
    tok = _token()
    if tok: req.add_header("Authorization", f"Bearer {tok}")
    try:
        with urllib.request.build_opener(_KeepTokenHome).open(req, timeout=60) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        hint = {401: " (the token in update_config.json was refused)", 403: " (too many checks this hour, or no access)",
                404: " (no release yet, or the repository is private: add a token to data/update_config.json)"}.get(e.code, "")
        raise UpdateError(f"GitHub answered {e.code}{hint}")
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        raise UpdateError(f"Could not reach GitHub: {getattr(e, 'reason', e)}")

def _git(*args):
    return subprocess.run(["git", "-C", str(APP_DIR), *args], capture_output=True, text=True, timeout=300)

def is_git_checkout() -> bool:
    if ANDROID or shutil.which("git") is None: return False
    try:
        return _git("ls-files", "--error-unmatch", Path(__file__).name).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False

# ---------------------------------------------------------------- this copy
def build_info() -> dict:
    try:
        d = json.loads(BUILD_INFO.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}

def local_version() -> str:
    """This copy's version for display, without going online."""
    v = build_info().get("version")
    if v: return v
    base = (APP_DIR / "VERSION").read_text(encoding="utf-8").strip()
    if is_git_checkout():
        r = _git("rev-parse", "--short", "HEAD")
        if r.returncode == 0: return f"{base} (git {r.stdout.strip()})"
    return base

def _app_hash() -> str:
    # An APK can hold compiled files, so there the hash recorded by the build counts.
    return (build_info().get("app_hash") if ANDROID else None) or tree_hash(tree(APP_DIR))

# ---------------------------------------------------------------- check
def _release() -> tuple:
    rel = json.loads(_get(f"https://api.github.com/repos/{REPO}/releases/latest", "application/vnd.github+json"))
    assets = {a["name"]: a for a in rel.get("assets", [])}
    if MANIFEST_ASSET not in assets:
        raise UpdateError("The latest release has no manifest yet (a build may still be running). Try again in a few minutes.")
    man = json.loads(_get(assets[MANIFEST_ASSET]["url"], "application/octet-stream"))
    return rel, assets, man

def check() -> dict:
    """What is newer than this copy. Everything the Updates screen shows."""
    rel, assets, man = _release()
    mine, subjects = banks.installed(), []
    for code, r in man["banks"].items():
        m = mine.get(code)
        row = {"code": code, "title": r["title"], "emoji": r.get("emoji", ""), "remote": r["version"], "remote_date": r["updated"],
               "remote_count": r["count"], "local": m and m["version"], "local_date": m and m["updated"],
               "local_count": m and m["count"], "bytes": r.get("bytes", 0)}
        if r.get("schema", 1) > banks.SCHEMA: row["state"] = "needs-app"
        elif not m: row["state"] = "new"
        elif (m["version"] or 0) > r["version"]: row["state"] = "ahead"
        elif tree(Path(m["dir"])) == r["files"]: row["state"] = "current"
        else: row["state"] = "update"
        subjects.append(row)
    for code, m in mine.items():
        if code not in man["banks"]:
            subjects.append({"code": code, "title": m["title"], "emoji": m["emoji"], "local": m["version"],
                             "local_date": m["updated"], "local_count": m["count"], "remote": None, "state": "local-only"})
    subjects.sort(key=lambda s: s["code"])
    git = is_git_checkout()
    app_new = _app_hash() != tree_hash(man["app"]["files"])
    same = not app_new                                  # the release has exactly this app: only question banks changed since
    if git and app_new:                                 # local commits the release doesn't have yet are not "an update"
        app_new = _git("merge-base", "--is-ancestor", man["commit"], "HEAD").returncode != 0
    apk = assets.get(APK_ASSET, {}).get("browser_download_url", "")
    if ANDROID and not apk: app_new = False             # that build produced no APK: nothing to install yet
    return {"version": local_version(), "latest": man["version"], "commit": man["commit"], "published": rel.get("published_at", ""),
            "app": "update" if app_new else "current", "app_same": same, "kind": "git" if git else "android" if ANDROID else "portable",
            "apk": apk, "subjects": subjects, "manifest": man}

# ---------------------------------------------------------------- apply
def _fetch(commit: str, path: str, sha: str) -> bytes:
    data = _get(f"https://raw.githubusercontent.com/{REPO}/{commit}/{urllib.parse.quote(path)}")
    if blob_sha(data) != sha:
        raise UpdateError(f"{path} does not match GitHub's hash. Nothing was changed.")
    return data

def _safe(rel: str) -> bool:
    p = Path(rel)
    return bool(rel) and not p.is_absolute() and ".." not in p.parts and "\\" not in rel and ":" not in rel

def _download(commit, subdir, files: dict, have: dict, dest: Path, step) -> list:
    """Fetch the files that differ into `dest`. Returns their relative paths."""
    todo = [r for r in sorted(files) if have.get(r) != files[r]]
    for i, rel in enumerate(todo):
        if not _safe(rel): raise UpdateError(f"The release lists an unsafe path: {rel}")
        step(i, len(todo))
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        (dest / rel).write_bytes(_fetch(commit, f"{subdir}/{rel}", files[rel]))
    step(len(todo), len(todo))
    return todo

def _install(new: Path, changed: list, gone: list, target: Path, backup: Path):
    """Move downloaded files into place; what they replace, and files deleted upstream, go to `backup`."""
    for rel in changed + gone:
        if (target / rel).is_file():
            (backup / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target / rel, backup / rel)
    for rel in changed:
        dst = target / rel; dst.parent.mkdir(parents=True, exist_ok=True)
        tmp = dst.with_name(dst.name + ".new")
        shutil.copyfile(new / rel, tmp); os.replace(tmp, dst)
    for rel in gone:
        try: (target / rel).unlink()
        except OSError: pass

def _apply_git() -> str:
    dirty = _git("status", "--porcelain", "--untracked-files=no")
    if dirty.returncode != 0: raise UpdateError(f"git status failed: {dirty.stderr.strip()}")
    if dirty.stdout.strip(): raise UpdateError("This clone has uncommitted changes. Commit or discard them, then update again.")
    before, tok = _git("rev-parse", "HEAD").stdout.strip(), _token()
    url = f"https://x-access-token:{tok}@github.com/{REPO}.git" if tok else f"https://github.com/{REPO}.git"
    r = _git("pull", "--ff-only", url, BRANCH)          # URL on the command line: a token never lands in .git/config
    if r.returncode != 0:
        raise UpdateError("git pull failed (local commits not on GitHub yet?): " + (r.stderr or r.stdout).strip().replace(tok or "\0", "***")[-400:])
    after = _git("rev-parse", "HEAD").stdout.strip()
    return "Already up to date." if before == after else f"Pulled {before[:7]} -> {after[:7]}: the app and every subject."

def apply(info: dict, app: bool, codes: list, progress=lambda text, done, total: None) -> dict:
    """Install the app update and/or the chosen subjects. Returns {"messages": [...], "restart": bool}."""
    if info["kind"] == "git":
        if not app and not codes: return {"messages": [], "restart": False}
        progress("Running git pull", 0, 1)
        return {"messages": [_apply_git()], "restart": True}
    man, msgs, restart = info["manifest"], [], False
    stamp = BACKUP_DIR / time.strftime("%Y%m%d_%H%M%S")
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for code in codes:
        if code not in man["banks"] or not banks.CODE.match(code): raise UpdateError(f"{code} is not in the latest release.")
        r = man["banks"][code]
        if r.get("schema", 1) > banks.SCHEMA: raise UpdateError(f"{code} needs a newer app. Update the app first.")
        with tempfile.TemporaryDirectory(prefix="bank_", dir=DATA_DIR) as tmp:
            target = BANKS_DIR / code; have = tree(target)
            changed = _download(man["commit"], f"{BANKS_SUBDIR}/{code}", r["files"], have, Path(tmp),
                                lambda i, n: progress(f"Downloading {code}", i, n))
            main = f"{code}.json"
            if main in changed:
                try: json.loads((Path(tmp) / main).read_text(encoding="utf-8"))["questions"]
                except (ValueError, KeyError): raise UpdateError(f"{code}'s question file is damaged. Nothing was changed.")
            changed.sort(key=lambda f: f == main)               # images first, so the new questions never point at nothing
            _install(Path(tmp), changed, sorted(set(have) - set(r["files"])), target, stamp / "Question_banks" / code)
        msgs.append(f"{code}: version {r['version']} installed ({r['count']} questions, {len(changed)} files).")
    if app and not ANDROID:
        with tempfile.TemporaryDirectory(prefix="app_", dir=DATA_DIR) as tmp:
            files, have = man["app"]["files"], tree(APP_DIR)
            changed = _download(man["commit"], APP_SUBDIR, files, have, Path(tmp), lambda i, n: progress("Downloading the app", i, n))
            for rel in changed:                                 # refuse a version that doesn't even compile
                if rel.endswith(".py"):
                    try: py_compile.compile(str(Path(tmp) / rel), cfile=str(Path(tmp) / "check.pyc"), doraise=True)
                    except py_compile.PyCompileError as e: raise UpdateError(f"{rel} does not compile. Nothing was changed. {e.msg}")
            _install(Path(tmp), changed, sorted(set(have) - set(files)), APP_DIR, stamp / "app")
        BUILD_INFO.write_text(json.dumps({"version": man["version"], "commit": man["commit"], "app_hash": tree_hash(files)}), encoding="utf-8")
        msgs.append(f"App {man['version']} installed ({len(changed)} files). Restart to use it."); restart = True
    return {"messages": msgs, "restart": restart}

# ---------------------------------------------------------------- background job for the UI
class Job:
    """One check or update at a time; the page polls status()."""
    def __init__(self):
        self._lock, self._s, self._info = threading.Lock(), {"busy": False}, None
    def status(self) -> dict:
        with self._lock: return dict(self._s)
    def _set(self, **k):
        with self._lock: self._s.update(k)
    def _run(self, text, fn):
        with self._lock:
            if self._s.get("busy"): return False
            self._s = {"busy": True, "text": text, "done": 0, "total": 0, "error": None, "result": None, "messages": None}
        def work():
            try: self._set(**fn())
            except UpdateError as e: self._set(error=str(e))
            except Exception as e: self._set(error=f"Unexpected problem: {e!r}")
            finally: self._set(busy=False)
        threading.Thread(target=work, daemon=True).start()
        return True
    def check(self):
        def go():
            self._info = check()
            return {"result": {k: v for k, v in self._info.items() if k != "manifest"}}
        return self._run("Checking GitHub for the latest version", go)
    def apply(self, app: bool, codes: list):
        def go():
            if not self._info: raise UpdateError("Check for updates first.")
            r = apply(self._info, app, codes, lambda t, i, n: self._set(text=t, done=i, total=n))
            try: self._info = check()
            except UpdateError: pass
            return {"messages": r["messages"], "restart": r["restart"], "result": {k: v for k, v in self._info.items() if k != "manifest"}}
        return self._run("Updating", go)

def main() -> int:
    """`app.py --update [CODE ...]`: no codes = the app and every subject that has something new."""
    import sys
    codes = [a.upper() for a in sys.argv[sys.argv.index("--update") + 1:]] if "--update" in sys.argv else []
    try:
        i = check(); print(f"This version:   {i['version']}\nLatest version: {i['latest']} ({i['published'][:10]})")
        for s in i["subjects"]: print(f"  {s['code']}: {s['state']}  (yours: {s['local'] or '-'}, latest: {s['remote'] or '-'})")
        want = codes or [s["code"] for s in i["subjects"] if s["state"] in ("update", "new")]
        app = not codes and i["app"] == "update"
        if not want and not app: print("Up to date."); return 0
        for m in apply(i, app, want, lambda t, a, b: None)["messages"]: print(m)
        return 0
    except UpdateError as e:
        print(f"Update failed: {e}"); return 1
