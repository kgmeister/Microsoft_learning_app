"""Finds the installed question banks: one folder per subject, <CODE>/<CODE>.json plus <CODE>/assets/."""
import json, re, threading
from pathlib import Path
from paths import BANK_ROOTS

SCHEMA = 1                                   # the bank format this app reads; a bank with a higher number needs a newer app
CODE = re.compile(r"^[A-Z]{2}-\d{3}$")
_cache, _lock = {}, threading.Lock()

def _read(path: Path):
    """Summary of a bank file (cached until the file changes), or None if it isn't a usable bank."""
    st = path.stat(); key = (str(path), st.st_mtime_ns, st.st_size)
    with _lock:
        if key in _cache: return _cache[key]
    try:
        b = json.loads(path.read_text(encoding="utf-8"))
        meta = {k: b.get(k) for k in ("code", "title", "cert", "emoji", "version", "updated", "exam")}
        meta.update(count=len(b["questions"]), schema=b.get("schema", 1), dir=str(path.parent), usable=b.get("schema", 1) <= SCHEMA)
        if meta["code"] != path.stem: meta = None
    except (OSError, ValueError, KeyError, TypeError):
        meta = None
    with _lock: _cache[key] = meta
    return meta

def installed() -> dict:
    """{code: summary}; when a subject is there twice (Android), the higher version wins, then the bundled copy."""
    out = {}
    for root in reversed(BANK_ROOTS):
        if not root.is_dir(): continue
        for d in sorted(root.iterdir()):
            f = d / f"{d.name}.json"
            if CODE.match(d.name) and f.is_file():
                m = _read(f)
                if m and m["usable"] and (d.name not in out or (m["version"] or 0) > (out[d.name]["version"] or 0)):
                    out[d.name] = m
    return out

def bank_file(code: str, rel: str):
    """Path of a file inside an installed subject's folder; None if it doesn't exist or points outside it."""
    m = installed().get(code)
    if not m: return None
    base = Path(m["dir"]).resolve(); p = (base / rel).resolve()
    return p if p.is_file() and base in p.parents else None
