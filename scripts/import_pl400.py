#!/usr/bin/env python3
"""One-time import (2026-12-24): the PL-400 quiz app's question notes -> Question_banks/AB-400.

    python scripts/import_pl400.py PATH_TO_PL400_REPO      (needs: pip install pyyaml markdown pillow)

Microsoft replaced exam PL-400 by AB-400 on 16 October 2026 (same certification, new outline). Questions, answers and lessons
come over unchanged; what's new is the topic of every question, chosen for the AB-400 outline. Kept for provenance:
Question_banks/AB-400/AB-400.json is the source of truth from now on. Question numbers are the PL-400 app's own."""
import glob, html, json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from shrink import shrink
from subjects import SUBJECTS
SRC = Path(sys.argv[1]).resolve(); OUT = Path(__file__).resolve().parents[1] / "Question_banks" / "AB-400"
sys.path.insert(0, str(SRC / "build"))
import md_to_json as pl
pl.md2html = lambda s: (s or "").strip()             # the PL-400 parser, but its text stays markdown

TA, SC, ALM, CS, PCF, PLUG, API, FUNC, FLOW, EVT, SYNC, CONN = (
    "Technical architecture", "Solution components", "Application lifecycle management", "Client scripting in model-driven apps", "PCF code components",
    "Dataverse plug-ins", "Platform APIs", "Azure Functions", "Cloud flows and Copilot Studio workflows", "Dataverse events", "Dataverse data synchronization", "Custom connectors")
CANVAS, TROUBLE, BOTS, PAGES, PBI = "Canvas apps and Power Fx", "App performance and troubleshooting", "Copilot Studio topics and chatbots", "Power Pages", "Power BI"
GROUP = {"Plug-ins & event pipeline": PLUG, "Custom APIs & business events": PLUG, "Bulk operations & API limits": API, "Platform APIs (Web API / Org Service)": API,
         "Azure Functions & messaging": EVT, "Custom connectors": CONN, "Power Automate cloud flows": FLOW, "Client API & form scripting": CS, "PCF code components": PCF,
         "Commands, ribbon & navigation": CS, "Power Pages / portals": PAGES, "Copilot Studio & chatbots": BOTS, "Data modelling & table types": TA, "Calculated & rollup columns": TA,
         "Business logic & automation design": TA, "Power Fx & canvas features": CANVAS, "Delegation & app performance": CANVAS, "Debugging & monitoring": TROUBLE,
         "Security & authentication": TA, "ALM, solutions & pipelines": ALM, "Data synchronization & events": SYNC, "Power BI integration": PBI}
# Questions whose PL-400 group points somewhere else in the AB-400 outline (each one read, 2026-12-24)
MOVE = {TA: [2, 188, 337, 752, 906, 1007, 1115, 1117, 1136, 1300, 1384, 1404, 1410, 1429], SC: [830], ALM: [143, 164, 316, 338, 827, 1073],
        CS: [146, 328, 825, 829, 1155, 1165, 1166, 1171, 1266], PCF: [1158, 1383], PLUG: [780, 784, 823, 824, 834, 1074, 1291, 1376, 1408],
        API: [1075, 1150, 1152, 1220, 1276, 1344, 1345, 1347], FUNC: [318, 725, 728, 908, 1168, 1169, 1270, 1343, 1392], FLOW: [339, 795, 826, 1083],
        EVT: [150, 190], SYNC: [102, 107, 183, 313, 315, 759, 1061, 1118, 1172, 1239, 1332], CONN: [4, 308, 340, 1301],
        CANVAS: [268, 952], TROUBLE: [821, 953, 955, 1035], PBI: [185]}
MOVED = {n: t for t, ns in MOVE.items() for n in ns}
STATUS = {"learn-keyed": "learn-keyed", "ai-authored": "practice", "ai-corrected": "corrected"}
RETIRED = "Data Export Service is retired. Azure Synapse Link for Dataverse replaces it"

# The PL-400 app named its sources; here they're "the exam bank" or "the source", like in every other subject
WORDS = [("PassLeader dump", "exam bank"), ("the PassLeader key", "the exam bank's key"), ("PassLeader answer", "Exam bank's answer"), ("exam dump", "exam bank"), ("ExamTopics printed", "The source printed"),
         ("the identical printing in ET-416", "a second printing in the source"), ("Older dump questions", "Older exam bank questions"), ("Dumps from", "Exam banks from"), ("the PL-400 tool", "the AB-400 tool"),
         ("PL-400 is a developer exam", "AB-400 is a developer exam"),
         ("it's If-Match: *; if it must not update, If-None-Match: *; to skip", "it's `If-Match: *`; if it must not update, `If-None-Match: *`; to skip")]      # the asterisks broke the bold
def words(s):
    for a, b in WORDS: s = s.replace(a, b)
    return re.sub(r"\bdump\b", "source", s)

def heads(s):                                        # bold lines on their own -> headings, the way the other case studies look
    return re.sub(r"^\*\*([^*\n]+?)[.:]?\*\*[ \t]*$", r"### \1", s, flags=re.M)

def main():
    b = {"schema": 1, **SUBJECTS["AB-400"], "version": 1, "updated": "2026-12-24", "sources": [
        {"key": "exambank", "label": "Exam bank", "note": "From the PL-400 quiz app: exam questions with a printed answer key"},
        {"key": "exambank2", "label": "Exam bank 2", "note": "From the PL-400 quiz app: exam questions printed without answers, answered from Microsoft Learn"},
        {"key": "practice", "label": "Practice", "note": "From the PL-400 quiz app: written for it from Microsoft Learn"}]}
    where = {t: d["name"] for d in b["domains"] for t in d["topics"]}
    pool = {q["id"]: q for q in json.loads((SRC / "build/pool.json").read_text(encoding="utf-8"))}
    raw = {q["id"]: q for f in sorted(glob.glob(str(SRC / "Output/study-notes/PL-400-*.md"))) for q in pl.parse_file(f)[1]}
    out, used = [], set()
    for i, p in pool.items():
        q = raw[i]; n = q["number"]; topic = MOVED.get(n) or GROUP[p["topic_group"]]
        stem, ans = q["stem_html"], re.sub(r"^### Answer[^\n]*\n+", "", q["answer_html"])
        for im in q.get("images") or []:             # figures the PL-400 app drew from a list instead of from the text
            if im["file"] in stem + ans + q["walkthrough_html"]: continue
            pic = f"\n\n![{im.get('caption') or 'Exhibit'}]({im['file']})"
            if im["role"] == "prompt": stem += pic
            else: ans += pic
        if q["source_answer_html"]: ans += "\n\n**The source's own answer**\n\n" + q["source_answer_html"]
        stem, ans = words(stem), words(ans)
        rec = {"id": f"AB400-{n:03d}", "number": n, "type": q["type"], "source": "practice" if q["ai"] else "exambank2" if q.get("et_number") else "exambank"}
        if q.get("original_format") in ("hotspot", "drag-drop"): rec["original_format"] = q["original_format"]
        if q.get("case_key"): rec["case"] = q["case_key"]; used.add(q["case_key"])
        rec["stem"] = stem
        rec["choices"] = [{k: v for k, v in (("id", c["id"]), ("text", re.sub(r"\s*\(for p\d+\)$", "", str(c["text"])) if c.get("for") else str(c["text"])), ("for", c.get("for")),
                           ("correct", bool(c.get("correct")) if q["type"] not in ("matching", "ordering") else None), ("position", c.get("position")), ("exp", html.unescape(words(c["exp"])))) if v is not None} for c in q["choices"]]
        if q.get("prompts"): rec["prompts"] = [{k: str(x[k]) for k in ("id", "text", "answer", "dump_alt") if x.get(k)} for x in q["prompts"]]
        if q["type"] not in ("matching", "ordering"): rec["correct_count"] = q["correct_count"]
        if q.get("dump_alt"): rec["dump_alt"] = q["dump_alt"]
        v = STATUS.get(q["verification"], q["verification"])
        rec.update(key_source={"practice": "learn", "exambank2": "learn", "exambank": "exam-bank"}[rec["source"]], origin=[f"PL-400 app #{n}"],
                   topic_group=where[topic], topic=topic, verification=v, confidence=q["confidence"])
        if q.get("deprecated"): rec["retired"] = RETIRED
        if v == "corrected": rec["original_answer"] = q["original_answer"]
        rec.update(answer=ans, walkthrough=words(q["walkthrough_html"]), exam_technique=words(q["exam_technique_html"]), sources=q["sources"])
        out.append(rec)
    out.sort(key=lambda q: q["number"])
    cases = {}
    for f in sorted((SRC / "Output/study-notes/cases").glob("*.md")):
        t = f.read_text(encoding="utf-8"); hs = list(pl.CHEAD.finditer(t))
        for k, h in enumerate(hs):
            body = re.split(r"^---\s*$", t[h.end():hs[k + 1].start() if k + 1 < len(hs) else len(t)], maxsplit=1, flags=re.M)[0]
            cases[h.group(1)] = {"title": h.group(2) or h.group(1), "body": heads(body.strip())}
    b["cases"] = {k: v for k, v in cases.items() if k in used}; b.update(questions=out, held=[])
    text = json.dumps(b, ensure_ascii=False, indent=1) + "\n"
    shutil.rmtree(OUT, ignore_errors=True); (OUT / "assets").mkdir(parents=True)
    (OUT / "AB-400.json").write_text(text, encoding="utf-8", newline="\n")
    pics = sorted(set(re.findall(r"\]\(assets/([^)]+)\)", text)))
    for x in pics: shrink(SRC / "Output/app/assets" / x, OUT / "assets" / x)
    from collections import Counter
    print(len(out), "questions,", len(pics), "pictures,", len(text) // 1024, "KB"); print(Counter(q["verification"] for q in out))
    for d in b["domains"]: print(d["name"], {t: sum(q["topic"] == t for q in out) for t in d["topics"]})

main()
