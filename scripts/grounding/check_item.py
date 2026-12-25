#!/usr/bin/env python3
"""check_item.py ID [ID ...] | --all    Checks work/out/<ID>.md against docs/BRIEF.md. ERR must be fixed; WARN is judgement.
The walkthrough and the exam card are checked by scripts/lesson.py. This file checks the rest: the header, the option
explanations, the answer, the quotes and the sources."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1]))
import lesson
from items import RAW, OUT, parse, source_key, parse_key
BANNED = ["it's important to note", "it is important to note", "one thing to keep in mind", "essentially",
          "in other words", "seamless", "robust", "in conclusion"]
VER = {"confirmed", "corrected", "dual-accepted", "disputed"}
FIX = RAW.parent / "fixes.json"
FIXES = json.loads(FIX.read_text(encoding="utf-8")) if FIX.exists() else {}
HELD = set(FIXES.get("held", {}))       # kept out of quizzes: no lesson needed
def as_built(q):
    """The question the way merge.py builds it, with the repairs in work/fixes.json. A lesson may quote either wording."""
    q = json.loads(json.dumps(q))
    for fld in ("stem", "case"):
        if q["id"] in FIXES.get(fld, {}): q[fld] = FIXES[fld][q["id"]]
    for cid, t in FIXES.get("option", {}).get(q["id"], {}).items(): next(c for c in q["choices"] if c["id"] == cid)["text"] = t
    t = json.dumps(q, ensure_ascii=False)
    for i, a, b in FIXES.get("replace", []):
        if i == q["id"]: t = t.replace(a, b)
    return json.loads(t)
strip = lambda s: re.sub(r"\s+", " ", re.sub(r"</?(?:q|i|b|code)>", "", s)).strip()
def norm(s):
    s = re.sub(r"[*`]", "", s.lower())
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"')): s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()

def load():
    out = {}
    for f in RAW.glob("*.json"):
        b = json.loads(f.read_text(encoding="utf-8"))
        for q in b["questions"]: out[q["id"]] = (q, b)
    return out

def check(q, b, it):
    E, W = [], []
    m, t = it["meta"], q["type"]
    bad = set(m) - {"verification", "confidence", "topic_group", "topic", "key", "retired", "note", "duplicate_of", "owner"}
    if bad: E.append(f"unknown header lines {bad}")
    ver = m.get("verification")
    if ver not in VER: E.append(f"verification '{ver}'")
    if m.get("confidence") not in ("high", "medium", "low"): E.append("confidence must be high, medium or low")
    if (m.get("topic_group"), m.get("topic")) not in {(d["name"], x) for d in b["domains"] for x in d["topics"]}:
        E.append(f"topic pair not in the list: {m.get('topic_group')} / {m.get('topic')}")
    if len(m.get("retired", "")) > 120: E.append("retired: over 120 characters")
    ids = [c["id"] for c in q["choices"]]
    changed = False
    if m.get("key"):
        try:
            k = parse_key(q, m["key"])
            if t == "matching":
                if set(k) != {p["id"] for p in q["prompts"]}: E.append("key must name every prompt")
                for p in q["prompts"]:
                    c = next((c for c in q["choices"] if c["id"] == k.get(p["id"])), None)
                    if not c or c.get("for", p["id"]) != p["id"]: E.append(f"key {p['id']} names an option it can't use")
            elif set(k) - set(ids): E.append("key names an unknown option")
            changed = k != source_key(q)
            if not changed: E.append("key equals the source's key: leave the line out")
        except Exception as x: E.append(f"key line unreadable: {x}")
    if changed != (ver in ("corrected", "dual-accepted")): E.append(f"{ver} and the key line don't fit together")
    if ver == "corrected" and q["key_source"] != "own" and not m.get("owner"): E.append("a portal or exam-bank key becomes dual-accepted, never corrected (only the owner can drop it: an `owner:` line)")
    if ver == "dual-accepted" and q["key_source"] == "own": E.append("an 'own' key becomes corrected, never dual-accepted")
    if list(it["exp"]) != ids: E.append(f"exp sections {list(it['exp'])} must be {ids}")
    hay = norm(" ".join(x["stem"] + " " + b["cases"].get(x.get("case"), {}).get("body", "") + " " + " ".join(c["text"] for c in x["choices"]) + " " +
                        " ".join(p["text"] for p in x.get("prompts", [])) for x in (q, as_built(q))))
    many = len(ids) >= 8
    for i, e in it["exp"].items():
        if re.search(r"<(?!/?(?:q|i|b|code)>)[a-zA-Z/]", e): E.append(f"{i}: only <b> <q> <i> <code> allowed")
        for g in ("b", "q", "i", "code"):
            if e.count(f"<{g}>") != e.count(f"</{g}>"): E.append(f"{i}: unbalanced <{g}>")
        if re.search(r"\*\*|`|\]\(", e): E.append(f"{i}: markdown inside exp")
        if len(e) > 640: E.append(f"{i}: {len(e)} characters (cap 600)")
        x = re.match(r"<b>(.*?)</b>", e)
        if not x or not re.search(r"[.:!?]$", x.group(1).strip()): E.append(f"{i}: must open with one <b>verdict sentence.</b>")
        n = len(strip(e)); lo, hi = (110, 330) if many or t in ("matching", "ordering") else (200, 500)
        if n < lo: W.append(f"{i}: short, {n} characters")
        if n > hi: W.append(f"{i}: long, {n} characters")
    ans, walk, tech = it.get("answer", ""), it.get("walkthrough", ""), it.get("exam", "")
    if not ans.startswith("**"): E.append("answer must open with the answer in bold")
    if len(strip(ans)) < 150: W.append("answer is thin")
    for v, lead in (("dual-accepted", "⚖️ **Two answers accepted.**"), ("disputed", "⚖️ **Where the sources disagree.**"), ("corrected", "✏️ **Corrected.**")):
        if ver == v and lead not in ans: E.append(f"answer needs the paragraph '{lead}'")
    if q["id"] in HELD: pass                          # kept out of quizzes: nobody sees its lesson. It's checked the day the question comes back
    elif "**Fast rule.**" in ans: E.append("a fast rule belongs on the exam card, not in the answer")
    elif not walk or not tech: E.append("every question needs '### walkthrough' and '### exam'")
    else:
        for e, w in (lesson.walk_problems(walk, hay), lesson.card_problems(tech, hay, ver)): E += e; W += w
    everything = " ".join(it["exp"].values()) + "\n" + ans + "\n" + walk + "\n" + tech
    own = " ".join(it["exp"].values()) + "\n" + ans        # lesson.py has done the walkthrough and the card
    nocode = re.sub(r"```.*?```", "", own, flags=re.S)
    if "—" in nocode: E.append("em-dash found")
    if re.search(r"\s–\s", nocode): E.append("spaced en-dash found")
    for x in BANNED:
        if re.search(r"\b" + re.escape(x) + r"\b", nocode, re.I): E.append(f"banned phrase '{x}'")
    for x in re.findall(r"\b[Oo]ptions? [A-H1-9]\b|\b[Cc]hoices? [A-H1-9]\b|\([A-H]\)|\b(?:AZ305|AZ104|AI200|AI103|AB100|GH600|AZ700|GH300)-\d+|\bp\d[a-f]\b|\bc\d\b", nocode): E.append(f"names an option or question by label: {x}")
    qs = re.findall(r"<q>(.*?)</q>", everything, re.S)
    for x in re.findall(r"<q>(.*?)</q>", own, re.S):
        if len(x.split()) > 14: E.append(f"quote over 14 words: {x[:70]}...")
    if len(qs) > len(it["src"]): E.append(f"{len(qs)} quotes but {len(it['src'])} sources: at most one quote per source page")
    if len(set(map(norm, qs))) != len(qs): E.append("the same quote is used twice")
    for x in re.findall(r"<i>(.*?)</i>", own, re.S):
        if norm(x) not in hay: E.append(f"<i>{x[:60]}</i> isn't verbatim in the question")
    for p in re.split(r"\n\s*\n", ans):
        if not p.lstrip().startswith(("|", "-", "1.", "```")) and len(strip(p)) > 620: W.append(f"paragraph of {len(strip(p))} characters: {p[:50]}...")
    if not 1 <= len(it["src"]) <= 6: E.append(f"{len(it['src'])} sources (2-5)")
    ok = r"https://learn\.microsoft\.com/en-us/" + (r"|https://docs\.github\.com/en/" if b["code"].startswith("GH-") else "") + (r"|https://code\.visualstudio\.com/docs/" if b["code"] == "GH-600" else "")
    for s in it["src"]:
        if not re.match(ok, s["url"]) or "/answers/" in s["url"] or "?" in s["url"].split("#")[0].replace("?view=", "").replace("?tabs=", "").replace("?pivots=", ""):
            E.append(f"source not allowed: {s['url']}")
        if s["title"].startswith("http"): E.append("source title is a URL")
    if len({s["url"] for s in it["src"]}) != len(it["src"]): E.append("a source is listed twice")
    return E, W

if __name__ == "__main__":
    Q = load(); ids = [a for a in sys.argv[1:] if a != "--full"]          # --full: accepted and ignored, every file is a full lesson now
    if ids == ["--all"]: ids = sorted(p.stem for p in OUT.glob("*.md"))
    ne = nw = 0
    for i in ids:
        q, b = Q[i]
        try: E, W = check(q, b, parse(OUT / f"{i}.md"))
        except FileNotFoundError: E, W = ["file missing"], []
        except Exception as x: E, W = [f"unreadable: {x!r}"], []
        ne += len(E); nw += len(W)
        for x in E: print(i, "ERR ", x)
        for x in W: print(i, "WARN", x)
    print(f"{len(ids)} checked: {ne} errors, {nw} warnings"); sys.exit(bool(ne))
