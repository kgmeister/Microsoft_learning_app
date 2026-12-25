"""Every question bank: structure, grounding fields, images, and the promises the app makes about them."""
import json, subprocess, sys
from pathlib import Path
import pytest
from check_banks import problems
ROOT = Path(__file__).resolve().parents[1]
FILES = sorted((ROOT / "Question_banks").glob("*/*.json"))

def test_all_subjects_are_there():
    assert {"AB-100", "AB-400", "AI-103", "AI-200", "AZ-104", "AZ-305", "AZ-700", "GH-600", "GH-300"} <= {f.stem for f in FILES}

@pytest.mark.parametrize("f", FILES, ids=lambda f: f.stem)
def test_bank(f):
    assert f.parent.name == f.stem
    assert b"\r" not in f.read_bytes(), "banks are stored with LF line ends: the updater compares exact bytes"
    assert problems(json.loads(f.read_text(encoding="utf-8")), f.parent) == []

def test_built_banks_match_the_pipeline():
    """Every subject with a file in work/raw is built by merge.py. An edit made straight in its bank would be lost at the next merge."""
    r = subprocess.run([sys.executable, str(ROOT / "scripts/grounding/merge.py"), "--check", "--checked-only"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout[-1500:] + r.stderr[-500:]

@pytest.mark.parametrize("f", FILES, ids=lambda f: f.stem)
def test_quotes_stay_short(f):
    if f.stem == "AB-400": pytest.skip("came over from the PL-400 app, whose lessons quote Learn at more length")
    import re
    for q in json.loads(f.read_text(encoding="utf-8"))["questions"]:
        t = " ".join([c["exp"] for c in q["choices"]] + [q.get(k, "") for k in ("answer", "walkthrough", "exam_technique")])
        for x in re.findall(r"<q>(.*?)</q>", t, re.S): assert len(x.split()) <= 14, (q["id"], x)
