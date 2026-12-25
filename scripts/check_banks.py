#!/usr/bin/env python3
"""Structural check of question banks. Usage: check_banks.py [file.json ...]   (default: every Question_banks/*/*.json)
Exit code 1 on any error. tests/ runs the same checks."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson
ROOT = Path(__file__).resolve().parents[1]
TYPES = {"single-select", "multi-select", "yes-no", "matching", "ordering"}
VERIF = {"confirmed", "corrected", "dual-accepted", "disputed", "learn-keyed", "practice", "unverified"}
NUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}

def problems(bank, folder=None, final=True, preview=None):
    """preview: questions nobody has checked yet ("unverified") are allowed. Default: while src/VERSION is below 1."""
    if preview is None: preview = (ROOT / "src" / "VERSION").read_text().strip().startswith("0.")
    out = []
    err = lambda q, m: out.append(f"{q.get('id', '?')}: {m}")
    topics = {(d["name"], t) for d in bank["domains"] for t in d["topics"]}
    srcs = {s["key"] for s in bank["sources"]}
    ids, nums, sigs, imgs = set(), set(), {}, set()
    for c in bank["cases"].values():
        imgs |= set(re.findall(r"\]\((assets/[^)]+)\)", c["body"]))
    for h in bank.get("held", []): imgs |= set(re.findall(r"\]\((assets/[^)]+)\)", h["stem"]))
    for q in bank["questions"]:
        t, ch = q.get("type"), q.get("choices") or []
        if q["id"] in ids or q["number"] in nums: err(q, "duplicate id/number")
        ids.add(q["id"]); nums.add(q["number"])
        if t not in TYPES: err(q, f"type {t}"); continue
        if len(q.get("stem", "")) < 15: err(q, "stem too short")
        if re.search(r"^#{1,6} ", re.sub(r"```.*?```", "", q["stem"], flags=re.S), re.M): err(q, "heading inside the stem")
        if re.search(r"Correct answer|Column [AB]:|(?<!\$)\{\{", q["stem"]): err(q, "stem leaks source markup")
        if q.get("source") not in srcs: err(q, f"source {q.get('source')}")
        if q.get("case") and q["case"] not in bank["cases"]: err(q, f"case {q['case']} missing")
        cid = [c["id"] for c in ch]
        if len(set(cid)) != len(cid): err(q, "choice ids repeat")
        if any(not c["text"].strip() for c in ch): err(q, "empty choice")
        if t in ("single-select", "multi-select", "yes-no"):
            n = sum(bool(c.get("correct")) for c in ch)
            if n != q.get("correct_count"): err(q, f"correct_count {q.get('correct_count')} but {n} correct")
            if t != "multi-select" and n != 1: err(q, f"{n} correct answers on a {t}")
            if t == "multi-select" and n < 2: err(q, "multi-select with fewer than 2 answers")
            if len({c["text"].strip().lower() for c in ch}) != len(ch): err(q, "two identical options")
            m = re.search(r"\b(?:which|choose|select|pick) (two|three|four|five)\b", q["stem"], re.I)
            if m and t == "multi-select" and NUM[m.group(1).lower()] != n: err(q, f"stem asks for {m.group(1)}, key has {n}")
            if any(a not in cid for a in q.get("dump_alt", [])): err(q, "dump_alt names an unknown choice")
        elif t == "matching":
            for p in q.get("prompts") or [err(q, "no prompts") or {"id": 0, "answer": None, "text": "x"}]:
                hit = [c for c in ch if c["id"] == p["answer"] and c.get("for", p["id"]) == p["id"]]
                if not hit: err(q, f"prompt {p['id']} has no valid answer")
                if p.get("dump_alt") and p["dump_alt"] not in cid: err(q, "dump_alt names an unknown choice")
                if not p["text"].strip(): err(q, "empty prompt")
        else:
            pos = sorted(c["position"] for c in ch if c.get("position"))
            if pos != list(range(1, len(pos) + 1)) or len(pos) < 2: err(q, f"positions {pos}")
        s = (re.sub(r"\W+", " ", q["stem"].lower()), tuple(sorted(c["text"].lower() for c in ch)),
             tuple(sorted(p["text"].lower() for p in q.get("prompts", []))))
        if s in sigs: err(q, f"duplicate of {sigs[s]}")
        sigs[s] = q["id"]
        imgs |= set(re.findall(r"\]\((assets/[^)]+)\)", " ".join(str(q.get(k, "")) for k in ("stem", "answer", "walkthrough", "exam_technique"))))
        if not final: continue
        if any(k.startswith("_") for k in q): err(q, "working field left in")
        if preview and q.get("verification") == "unverified": continue
        if q.get("verification") not in VERIF - {"unverified"}: err(q, f"verification {q.get('verification')}")
        if (q.get("topic_group"), q.get("topic")) not in topics: err(q, f"topic {q.get('topic_group')} / {q.get('topic')}")
        if not q.get("sources"): err(q, "no Microsoft Learn source")
        for s in q.get("sources", []):
            vs = r"|code\.visualstudio\.com/docs" if bank["code"] == "GH-600" else ""
            if not re.match(rf"https://(learn\.microsoft\.com|docs\.github\.com{vs})/", s["url"]) or re.search(r"[^\x21-\x7e]", s["url"]):
                err(q, f"source {s['url']}")
        for c in ch:
            if len(re.sub(r"<[^>]+>", "", c.get("exp", ""))) < 40: err(q, f"option {c['id']} has no real explanation")
        if not q.get("answer"): err(q, "no answer detail")
        dual = q.get("dump_alt") or any(p.get("dump_alt") for p in q.get("prompts", []))
        if bool(dual) != (q.get("verification") == "dual-accepted"): err(q, "dual-accepted and dump_alt disagree")
        for m in lesson.problems(q, bank["cases"].get(q.get("case"), {}).get("body", ""))[0]: err(q, m)       # walkthrough and exam card
    if folder:
        have = {f"assets/{p.name}" for p in (Path(folder) / "assets").glob("*")} if (Path(folder) / "assets").exists() else set()
        for i in sorted(imgs - have): out.append(f"missing image {i}")
        for i in sorted(have - imgs): out.append(f"unused image {i}")
    return out

if __name__ == "__main__":
    raw = "--raw" in sys.argv
    files = [Path(a) for a in sys.argv[1:] if not a.startswith("--")] or sorted((ROOT / "Question_banks").glob("*/*.json"))
    bad = 0
    for f in files:
        b = json.loads(f.read_text(encoding="utf-8"))
        p = problems(b, None if raw else f.parent, not raw)
        bad += len(p)
        print(f"{b['code']}: {len(b['questions'])} questions, {len(p)} problems")
        for x in p[:60]: print("   ", x)
    sys.exit(bool(bad))
