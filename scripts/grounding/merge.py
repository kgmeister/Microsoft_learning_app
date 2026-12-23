#!/usr/bin/env python3
"""work/raw + work/out -> Question_banks/. Refuses questions that aren't grounded unless --partial (they stay 'unverified')
or --checked-only (they stay out of the bank until they're checked: the way to release while a new batch is in progress).

    python merge.py [--only CODE] [--partial | --checked-only] [--dest DIR] [--version N, default: one higher for every bank that changed] [--date YYYY-MM-DD]"""
import json, re, shutil, sys, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1]))
from items import RAW, OUT, REPO, parse, apply
arg = lambda n, d: sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
only = arg("--only", None)          # one subject: the way to release it while another one is still being checked
partial, checked_only = "--partial" in sys.argv, "--checked-only" in sys.argv
dest = Path(arg("--dest", REPO / "Question_banks"))
version, date = arg("--version", "auto"), arg("--date", datetime.date.today().isoformat())
def shrink(src, dst):
    """Exhibits are tables and portal screenshots: 1100 px and 64 colours stay sharp at a fraction of the size."""
    from PIL import Image
    im = Image.open(src)
    if dst.suffix.lower() in (".jpg", ".jpeg"):
        im = im.convert("RGB")
        if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.save(dst, quality=82, optimize=True)
    else:
        bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im.convert("RGBA")); im = bg.convert("RGB")
        if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.quantize(64, dither=Image.Dither.NONE).save(dst, optimize=True)
    if dst.stat().st_size >= src.stat().st_size: shutil.copyfile(src, dst)
FIX = REPO / "work" / "fixes.json"          # decisions made after review: {"drop": {id: kept_id}, "stem": {id: text}, ...}
fix = json.loads(FIX.read_text(encoding="utf-8")) if FIX.exists() else {}
missing, TODO = 0, "Not checked yet"
def fixed(q):
    t = json.dumps(q, ensure_ascii=False)
    for i, a, b in fix.get("replace", []):
        if i == q["id"]:
            if a not in t: print("  fix not found:", i, a)
            t = t.replace(a, b)
    return json.loads(t)
for f in sorted(RAW.glob("*.json")):
    if only and f.stem != only: continue
    b = json.loads(f.read_text(encoding="utf-8")); code, out, todo = b["code"], [], 0
    by = {q["id"]: q for q in b["questions"]}
    for d, k in fix.get("drop", {}).items():
        if d in by: by[k]["origin"] += by[d]["origin"]
    for q in b["questions"]:
        if q["id"] in fix.get("drop", {}): continue
        if q["id"] in fix.get("held", {}):
            b["held"].append({"origin": q["origin"], "stem": q["stem"], "choices": [c["text"] for c in q["choices"]], "why": fix["held"][q["id"]]}); continue
        for fld in ("stem", "case"):
            if q["id"] in fix.get(fld, {}): q[fld] = fix[fld][q["id"]]
        for cid, t in fix.get("option", {}).get(q["id"], {}).items():
            next(c for c in q["choices"] if c["id"] == cid)["text"] = t
        p = OUT / f"{q['id']}.md"
        if p.exists():
            out.append(apply(q, parse(p)))
            if q["id"] in fix.get("also_orders", {}): out[-1]["also_orders"] = fix["also_orders"][q["id"]]
        else:
            missing += 1
            if checked_only: continue
            q = {k: v for k, v in q.items() if not k.startswith("_")}
            q.update(verification="unverified", topic_group=TODO, topic=TODO, sources=[],
                     answer="**The answer above is the source's own.** It hasn't been compared with Microsoft Learn yet, so there's no explanation.")
            for c in q["choices"]: c["exp"] = ""
            todo += 1
            out.append(q)
    out = [fixed(q) for q in out]                       # ids stay as they are, gaps included: saved quizzes use them
    if checked_only:                                    # nothing in the bank may point at a question that isn't there yet
        b["cases"] = {k: v for k, v in b["cases"].items() if any(q.get("case") == k for q in out)}
        b["sources"] = [s for s in b["sources"] if any(q["source"] == s["key"] for q in out)]
    if todo: b["domains"].append({"name": TODO, "weight": "", "topics": [TODO]})
    d = dest / code; d.mkdir(parents=True, exist_ok=True); old = d / f"{code}.json"
    old = json.loads(old.read_text(encoding="utf-8")) if old.exists() else {"version": 0}
    b.update(questions=out, version=old["version"], updated=old.get("updated"))
    if b != old: b.update(version=old["version"] + 1 if version == "auto" else int(version), updated=date)      # only changed banks move
    (d / f"{code}.json").write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    used = set(re.findall(r"\]\(assets/([^)]+)\)", json.dumps(b, ensure_ascii=False)))
    for p in (d / "assets").glob("*"):
        if p.name not in used: p.unlink()
    if used:
        (d / "assets").mkdir(exist_ok=True)
        for u in sorted(used):
            if not (d / "assets" / u).exists(): shrink(REPO / "legacy/question-bank-sources" / code / "assets" / u, d / "assets" / u)
    print(code, len(out), "questions,", len(used), "images,", (d / f"{code}.json").stat().st_size // 1024, "KB")
if missing: print(f"{missing} questions are not grounded")
sys.exit(1 if missing and not (partial or checked_only) else 0)
