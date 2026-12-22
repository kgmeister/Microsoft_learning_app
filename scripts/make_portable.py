#!/usr/bin/env python3
r"""
Builds the portable app: a folder you copy anywhere (another drive, a USB stick) and start. Nothing is installed, and
nothing is written outside the folder.

    python scripts/make_portable.py                     -> dist/CertQuiz/ for the system it runs on
    python scripts/make_portable.py --archive           -> also dist/CertQuiz-<system>.zip (Windows) or .tar.gz
    python scripts/make_portable.py --python DIR        macOS/Linux: the relocatable Python to put in (see build.yml)

    Cert Quiz.cmd / Cert Quiz.command / cert-quiz.sh    start this
    app/             the app: a copy of src/ (the updater keeps it in step)
    Question_banks/  one folder per subject (the updater downloads the ones you pick)
    runtime/         a private Python. The app needs no other packages.
    data/            settings, the quiz in progress, update backups: everything the app writes

Windows uses the official python.org files, signed by the Python Software Foundation, and a .cmd launcher instead of an
.exe: Windows 11 Smart App Control blocks unsigned programs, and any .exe we built would be unsigned.
"""
import argparse, json, os, platform, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import updater
SRC, OUT = ROOT / "src", ROOT / "dist" / "CertQuiz"
SKIP_TOP = {"Scripts", "Doc", "Tools", "tcl", "include", "libs", "share", "NEWS.txt"}
SKIP_LIB = {"site-packages", "test", "idlelib", "tkinter", "turtledemo", "__pycache__", "ensurepip", "lib2to3", "pydoc_data", "lib-tk"}
SKIP_DLL = ("tcl", "tk", "_tkinter", "_test")
CMD = '@echo off\r\nrem Cert Quiz - portable. Starts the app from this folder; nothing is installed.\r\nstart "" "%~dp0runtime\\pythonw.exe" -E -s "%~dp0app\\app.py" %*\r\n'
SH = '#!/bin/sh\n# Cert Quiz - portable. Starts the app from this folder; nothing is installed.\nhere="$(cd "$(dirname "$0")" && pwd)"\nnohup "$here/runtime/bin/python3" -E -s "$here/app/app.py" "$@" >/dev/null 2>&1 &\n'

def windows_runtime(dest):
    for item in Path(sys.base_prefix).iterdir():
        if item.name in SKIP_TOP: continue
        if item.is_file(): shutil.copy2(item, dest / item.name)
        elif item.name == "DLLs":
            (dest / "DLLs").mkdir()
            for f in item.iterdir():
                if not f.name.lower().startswith(SKIP_DLL): shutil.copy2(f, dest / "DLLs" / f.name)
        elif item.name == "Lib":
            shutil.copytree(item, dest / "Lib", ignore=lambda d, names: [n for n in names if n in SKIP_LIB])

def unix_runtime(base: Path, dest: Path):
    skip = SKIP_LIB | {"tcl8.6", "tk8.6", "tcl9.0", "tk9.0", "tcl9", "tcl8", "itcl4.2.4", "thread2.8.9", "pkgconfig"}
    shutil.copytree(base / "lib", dest / "lib", symlinks=True, ignore=lambda d, names: [n for n in names if n in skip or n.startswith(("libtcl", "libtk", "config-3", "_tkinter", "_test"))])
    (dest / "bin").mkdir()
    real = (base / "bin" / "python3").resolve()
    shutil.copy2(real, dest / "bin" / "python3")

def system_name():
    if os.name == "nt": return "windows"
    arch = {"x86_64": "x64", "aarch64": "arm64", "arm64": "arm64"}.get(platform.machine(), platform.machine())
    return ("macos-" if sys.platform == "darwin" else "linux-") + arch

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--archive", action="store_true"); ap.add_argument("--python")
    a = ap.parse_args()
    if OUT.exists(): shutil.rmtree(OUT)
    for d in ("runtime", "data"): (OUT / d).mkdir(parents=True)
    if os.name == "nt": windows_runtime(OUT / "runtime")
    else:
        if not a.python: sys.exit("On macOS and Linux pass --python <folder of a relocatable Python> (python-build-standalone).")
        unix_runtime(Path(a.python), OUT / "runtime")
    files = updater.tree(SRC)
    for rel in files:
        (OUT / "app" / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(SRC / rel, OUT / "app" / rel)
    shutil.copytree(ROOT / "Question_banks", OUT / "Question_banks")
    version = os.environ.get("CERTQUIZ_VERSION") or (SRC / "VERSION").read_text().strip()
    commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    (OUT / "app" / "build_info.json").write_text(json.dumps({"version": version, "commit": commit, "app_hash": updater.tree_hash(files)}), encoding="utf-8")
    (OUT / "data" / "README.txt").write_text("Settings, your quiz in progress and update backups are kept here.\n", encoding="ascii")
    name = "Cert Quiz.cmd" if os.name == "nt" else "Cert Quiz.command" if sys.platform == "darwin" else "cert-quiz.sh"
    (OUT / name).write_bytes((CMD if os.name == "nt" else SH).encode("ascii")); (OUT / name).chmod(0o755)
    py = OUT / "runtime" / ("python.exe" if os.name == "nt" else "bin/python3")
    r = subprocess.run([str(py), "-E", "-s", "-c", "import sys; sys.path.insert(0, sys.argv[1]); import ssl, app, updater, banks; "
                        "print(sys.version.split()[0], updater.local_version(), sorted(banks.installed()))", str(OUT / "app")], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr[-1500:])
    if r.returncode: sys.exit("The portable runtime check FAILED.")
    for c in OUT.rglob("__pycache__"): shutil.rmtree(c)
    print(f"Built {OUT} ({sum(f.stat().st_size for f in OUT.rglob('*') if f.is_file() and not f.is_symlink()) / 1e6:.0f} MB), version {version}")
    if a.archive:
        print("Archive:", shutil.make_archive(str(ROOT / "dist" / f"CertQuiz-{system_name()}"), "zip" if os.name == "nt" else "gztar", OUT.parent, OUT.name))

if __name__ == "__main__": main()
