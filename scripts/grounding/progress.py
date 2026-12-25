#!/usr/bin/env python3
"""How far the Microsoft Learn check is: work/raw (every question) against work/out (checked ones).

    python scripts/grounding/progress.py [--write]     --write also puts the table into STATUS.md"""
import json, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lesson
from items import RAW, OUT, REPO, parse
T, L = Counter(), []
L.append("| Subject | Questions | Checked | Full lessons | Current shape | Both accepted | Disputed | Corrected |\n|---|---|---|---|---|---|---|---|")
fix = RAW.parent / "fixes.json"; skip = {**json.loads(fix.read_text()).get("held", {}), **json.loads(fix.read_text()).get("drop", {})} if fix.exists() else {}
for f in sorted(RAW.glob("*.json")):
    b = json.loads(f.read_text(encoding="utf-8")); c = Counter()
    for q in b["questions"]:
        if q["id"] in skip: continue
        p = OUT / f"{q['id']}.md"; c["n"] += 1
        if p.exists(): d = parse(p); c["done"] += 1; c["full"] += bool(d.get("walkthrough")); c["new"] += lesson.shape(d.get("walkthrough"), d.get("exam")) == 2; c[d["meta"]["verification"]] += 1
    T += c
    L.append(f"| {b['code']} | {c['n']} | {c['done']} | {c['full']} | {c['new']} | {c['dual-accepted']} | {c['disputed']} | {c['corrected']} |")
for f in sorted((REPO / "Question_banks").glob("*/*.json")):          # AB-400 came over finished: it has no files in work/
    if (RAW / f.name).exists(): continue
    b = json.loads(f.read_text(encoding="utf-8")); v = Counter(q["verification"] for q in b["questions"]); n = len(b["questions"])
    c = Counter({"n": n, "done": n - v["unverified"], "full": sum(bool(q.get("walkthrough")) for q in b["questions"]),
                 "new": sum(lesson.shape(q.get("walkthrough"), q.get("exam_technique")) == 2 for q in b["questions"])}); c.update({k: v[k] for k in ("dual-accepted", "disputed", "corrected")}); T += c
    L.append(f"| {b['code']} | {n} | {c['done']} | {c['full']} | {c['new']} | {c['dual-accepted']} | {c['disputed']} | {c['corrected']} |")
L.append(f"| **Total** | **{T['n']}** | **{T['done']}** | **{T['full']}** | **{T['new']}** | {T['dual-accepted']} | {T['disputed']} | {T['corrected']} |")
print("\n".join(L))
if "--write" in sys.argv:
    p = REPO / "STATUS.md"; t = p.read_text(encoding="utf-8")
    p.write_text(re.sub(r"(<!-- progress -->\n).*?(<!-- /progress -->)", lambda m: m[1] + "\n".join(L) + "\n" + m[2], t, flags=re.S), encoding="utf-8", newline="\n")
