#!/usr/bin/env python3
"""Writes manifest.json for a release: every app file and question-bank file with git's hash of its content.
The apps' updater compares itself with this list (see src/updater.py).   make_manifest.py VERSION COMMIT OUT"""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import updater

def manifest(version, commit):
    banks = {}
    for d in sorted((ROOT / "Question_banks").iterdir()):
        f = d / f"{d.name}.json"
        if not f.is_file(): continue
        b = json.loads(f.read_text(encoding="utf-8"))
        banks[d.name] = {"title": b["title"], "emoji": b["emoji"], "version": b["version"], "updated": b["updated"], "schema": b["schema"],
                         "count": len(b["questions"]), "bytes": sum(p.stat().st_size for p in d.rglob("*") if p.is_file()), "files": updater.tree(d)}
    return {"manifest": 1, "version": version, "commit": commit, "app": {"files": updater.tree(ROOT / "src")}, "banks": banks}

if __name__ == "__main__":
    m = manifest(sys.argv[1], sys.argv[2])
    Path(sys.argv[3]).write_text(json.dumps(m, indent=1), encoding="utf-8")
    print(m["version"], len(m["app"]["files"]), "app files;", ", ".join(f"{k} v{v['version']}" for k, v in m["banks"].items()))
