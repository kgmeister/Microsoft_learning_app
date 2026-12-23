#!/usr/bin/env python3
"""check_item.py [--full] ID [ID ...] | --all    Checks work/out/<ID>.md against BRIEF.md. ERR must be fixed; WARN is judgement.
--full: the file must have the full lesson. Without it, a file is checked as whatever it is (always full for FULL subjects)."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from items import RAW, OUT, parse, source_key, parse_key
H4 = ["How it actually works", "Decision rule", "Beginner trap", "Related details worth banking"]
TECH = ["Spot it.", "Trigger words.", "The trap.", "Fast rule.", "Under pressure."]
BANNED = ["it's important to note", "it is important to note", "one thing to keep in mind", "essentially",
          "in other words", "seamless", "robust", "in conclusion"]
VER = {"confirmed", "corrected", "dual-accepted", "disputed"}
FULL = {"AZ-305", "AZ-700", "GH-300", "GH-600"}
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
    full = b["code"] in FULL or "--full" in sys.argv or bool(it.get("walkthrough") or it.get("exam"))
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
    case = b["cases"].get(q.get("case"), {}).get("body", "")
    hay = norm(q["stem"] + " " + case + " " + " ".join(c["text"] for c in q["choices"]) + " " + " ".join(p["text"] for p in q.get("prompts", [])))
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
    if not full:
        if "**Fast rule.**" not in ans: E.append("answer must end with a **Fast rule.** line")
    else:
        if "**Fast rule.**" in ans: E.append("the Fast rule belongs in the exam section now, not in the answer")
        h = re.findall(r"^#### (.+)$", walk, re.M)
        if len(h) != 5 or not re.match(r"What .+, in plain English$", h[0]) or h[1:] != H4: E.append(f"walkthrough needs the five #### sections, got {h}")
        else:
            br = walk[:walk.index("#### ")].strip(); how = walk.split("#### How it actually works")[1].split("#### Decision rule")[0]
            if "<i>" not in br: E.append("bridge must quote the stem in <i>")
            if len(strip(br)) < 230: W.append("bridge is thin")
            if not 2 <= len(re.findall(r"^##### ", how, re.M)) <= 4: E.append("'How it actually works' needs 2-4 ##### mechanisms")
            if len(re.findall(r"^\|[-: |]+\|\s*$", walk, re.M)) != 1: E.append("walkthrough needs exactly one table")
            if not re.match(r"\s*\*\*", walk.split("#### Decision rule")[1]): E.append("Decision rule must be bold")
            n5 = len(re.findall(r"^- \*\*", walk.split("#### Related details worth banking")[1], re.M))
            if not 2 <= n5 <= 4: E.append("Related details needs 2-4 bullets with bold leads")
            L = len(strip(re.sub(r"[#*|]", "", walk)))
            if L < 3000: W.append(f"walkthrough is thin, {L} characters")
            if L > 6000: W.append(f"walkthrough is long, {L} characters")
        ps = [p for p in re.split(r"\n\s*\n", tech) if p.strip()]
        if [re.match(r"\*\*(.+?)\*\*", p.strip()).group(1) if re.match(r"\*\*(.+?)\*\*", p.strip()) else None for p in ps] != TECH:
            E.append("exam needs exactly the five bold-led paragraphs")
        elif not re.search(r"second|minute", ps[4]): W.append("Under pressure has no time cue")
        elif not 4 <= ps[1].count("·") + 1 <= 7: W.append("Trigger words: 5-6 phrases")
    everything = " ".join(it["exp"].values()) + "\n" + ans + "\n" + walk + "\n" + tech
    nocode = re.sub(r"```.*?```", "", everything, flags=re.S)
    if "—" in nocode: E.append("em-dash found")
    if re.search(r"\s–\s", nocode): E.append("spaced en-dash found")
    for x in BANNED:
        if re.search(r"\b" + re.escape(x) + r"\b", nocode, re.I): E.append(f"banned phrase '{x}'")
    for x in re.findall(r"\b[Oo]ptions? [A-H1-9]\b|\b[Cc]hoices? [A-H1-9]\b|\([A-H]\)|\b(?:AZ305|AZ104|AI200|AI103|AB100|GH600|AZ700|GH300)-\d+|\bp\d[a-f]\b|\bc\d\b", nocode): E.append(f"names an option or question by label: {x}")
    qs = re.findall(r"<q>(.*?)</q>", everything, re.S)
    for x in qs:
        if len(x.split()) > 14: E.append(f"quote over 14 words: {x[:70]}...")
    if len(qs) > len(it["src"]): E.append(f"{len(qs)} quotes but {len(it['src'])} sources: at most one quote per source page")
    if len(set(map(norm, qs))) != len(qs): E.append("the same quote is used twice")
    for x in re.findall(r"<i>(.*?)</i>", everything, re.S):
        if norm(x) not in hay: E.append(f"<i>{x[:60]}</i> isn't verbatim in the question")
    for p in re.split(r"\n\s*\n", ans + "\n\n" + walk + "\n\n" + tech):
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
    Q = load(); ids = [a for a in sys.argv[1:] if a != "--full"]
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
