"""Shared by the grounding tools: read a grounded question file, apply it to a bank question."""
import re
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
RAW, OUT = REPO / "work" / "raw", REPO / "work" / "out"
SECTIONS = ("answer", "walkthrough", "exam", "sources")

def parse(path):
    t = Path(path).read_text(encoding="utf-8").replace("\r", "").strip()
    m = re.match(r"---\n(.*?)\n---\n(.*)$", t, re.S)
    if not m: raise ValueError("no --- header block")
    meta = {}
    for line in m.group(1).split("\n"):
        if line.strip():
            k, _, v = line.partition(":"); meta[k.strip()] = v.strip()
    it = {"meta": meta, "exp": {}}
    for part in re.split(r"^### (?=exp \S+\s*$|(?:%s)\s*$)" % "|".join(SECTIONS), m.group(2), flags=re.M)[1:]:
        head, _, body = part.partition("\n"); head = head.strip()
        if head.startswith("exp "): it["exp"][head[4:].strip()] = re.sub(r"\s*\n\s*", " ", body.strip())
        else: it[head] = body.strip()
    it["src"] = [{"title": a.strip(), "url": b.strip()} for a, b in
                 re.findall(r"^\s*-\s+\[(.+)\]\((\S+?)\)\s*$", it.get("sources", ""), re.M)]
    return it

def source_key(q):
    if q["type"] == "matching": return {p["id"]: p["answer"] for p in q["prompts"]}
    if q["type"] == "ordering": return [c["id"] for c in sorted((c for c in q["choices"] if c.get("position")), key=lambda c: c["position"])]
    return sorted(c["id"] for c in q["choices"] if c.get("correct"))

def parse_key(q, s):
    if q["type"] == "matching": return dict(re.split(r"\s*=\s*", x.strip()) for x in s.split(",") if x.strip())
    if q["type"] == "ordering": return [x.strip() for x in s.split(">")]
    return sorted(x.strip() for x in s.split(","))

def texts(q, ids):
    t = {c["id"]: c["text"] for c in q["choices"]}
    if isinstance(ids, dict): return "; ".join(f"{p['text']} {t[ids[p['id']]]}" for p in q["prompts"])
    return ("; " if q["type"] != "ordering" else " > ").join(t[i] for i in ids)

def apply(q, it):
    """Grounded content -> final bank question (new dict)."""
    m, old = it["meta"], source_key(q)
    q = {k: v for k, v in q.items() if not k.startswith("_")}
    q["choices"] = [dict(c) for c in q["choices"]]
    ver = m["verification"]
    if m.get("key"):
        new = parse_key(q, m["key"])
        if q["type"] == "matching":
            q["prompts"] = [dict(p) for p in q["prompts"]]
            for p in q["prompts"]:
                if new[p["id"]] != p["answer"]:
                    if ver == "dual-accepted": p["dump_alt"] = p["answer"]
                    p["answer"] = new[p["id"]]
        else:
            if ver == "dual-accepted": q["dump_alt"] = old
            for c in q["choices"]:
                if q["type"] == "ordering":
                    c.pop("position", None)
                    if c["id"] in new: c["position"] = new.index(c["id"]) + 1
                else: c["correct"] = c["id"] in new
            if q["type"] == "ordering": q["choices"].sort(key=lambda c: c.get("position", 99))
            else:
                q["correct_count"] = len(new)
                if q["type"] == "single-select" and len(new) > 1: q["type"] = "multi-select"
        if ver == "corrected": q["original_answer"] = texts(q, old)
    for c in q["choices"]: c["exp"] = it["exp"].get(c["id"], "")
    q.update(topic_group=m["topic_group"], topic=m["topic"], verification=ver, confidence=m.get("confidence", "high"))
    if m.get("retired"): q["retired"] = m["retired"]
    q["answer"] = it.get("answer", "")
    if it.get("walkthrough"): q["walkthrough"] = it["walkthrough"]
    if it.get("exam"): q["exam_technique"] = it["exam"]
    q["sources"] = it["src"]
    return q
