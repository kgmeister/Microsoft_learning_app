#!/usr/bin/env python3
"""Rewrites lessons in bulk (docs/Teaching-model.md, docs/REFINE.md). Only the walkthrough and the exam card change.

    refine.py status                    lessons in the current shape, per subject
    refine.py batches CODE [SIZE] [--all]
                                        work/batches/<CODE>-r<nn>.md: the questions that aren't in the current shape.
                                        --all: every question, for the day the teaching model changes again
    refine.py check [ID ...]            checks work/refine/<ID>.md (no IDs: every file there)
    refine.py apply [ID ...] [--date YYYY-MM-DD]
                                        puts checked files into work/out/<ID>.md, or straight into a bank that has
                                        no files in work/ (AB-400). Then run merge.py and the usual checks.
    --allow-new-facts                   with check or apply: a number, a piece of code or a quote that the checked text
                                        doesn't have is a warning instead of an error. Only after you've confirmed it on
                                        Learn, or in an earlier version of the same lesson.

The author's brief is docs/REFINE.md. Every subject works the same way here, AB-400 included."""
import datetime, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); sys.path.insert(0, str(Path(__file__).parents[1]))
import lesson
from items import OUT, REPO
BANKS, NEW, BATCHES = REPO / "Question_banks", REPO / "work" / "refine", REPO / "work" / "batches"
ALLOW = "--allow-new-facts" in sys.argv
SIZE = {"AB-400": 15}                # its lessons are longer and quote more, so a batch holds fewer

def banks():
    return {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in sorted(BANKS.glob("*/*.json"))}

def case_of(q, b): return b["cases"].get(q.get("case"), {}).get("body", "")

def read(p):
    t = p.read_text(encoding="utf-8").replace("\r", "").strip()
    m = re.match(r"### walkthrough\n(.*?)\n### exam\n(.*)$", t, re.S)
    if not m or re.search(r"^### ", m[1] + "\n" + m[2], re.M): raise ValueError("needs exactly two sections: '### walkthrough', then '### exam'")
    return m[1].strip(), m[2].strip()

def checked_text(q, b):
    """Everything about the question that has been checked on Microsoft Learn: the only place a rewrite may take facts from."""
    return "\n".join([q["stem"], case_of(q, b), q.get("answer", ""), q.get("walkthrough", ""), q.get("exam_technique", ""), q.get("retired", "")]
                     + [c["text"] + " " + c.get("exp", "") for c in q["choices"]] + [p["text"] for p in q.get("prompts") or []])

def new_facts(text, old):
    """Numbers and code in the rewrite that the checked text doesn't have: the usual shape of a fact from memory."""
    old = re.sub(r"</?code>|`", "", old); body = re.sub(r"^\s*\d+\. ", "", re.sub(r"```.*?```", "", text, flags=re.S), flags=re.M)
    nums = {n for n in re.findall(r"(?<![\w.])\d[\d,.]*\d|(?<![\w.])\d", re.sub(r"`[^`\n]*`", "", body)) if not re.search(r"(?<![\d.,])" + re.escape(n) + r"(?!\d)", old)}
    code = {c for c in re.findall(r"`([^`\n]+)`", body) if c not in old}
    return sorted(nums) + sorted(code)

def check(i, q, b):
    try: walk, card = read(NEW / f"{i}.md")
    except FileNotFoundError: return ["file missing"], []
    except ValueError as x: return [str(x)], []
    hay = lesson.haystack(q, case_of(q, b))
    E, W = lesson.walk_problems(walk, hay)
    for e, w in (lesson.card_problems(card, hay, q.get("verification")), lesson.answer_problems(q, walk, card)): E += e; W += w
    old_q = set(map(lesson.norm, re.findall(r"<q>(.*?)</q>", " ".join(c.get("exp", "") for c in q["choices"]) + q.get("answer", ""), re.S)))
    for x in re.findall(r"<q>(.*?)</q>", walk, re.S):
        if lesson.norm(x) in old_q: E.append(f"this quote is already in the option explanations or the answer: {x[:50]}...")
        elif lesson.norm(x) not in lesson.norm(checked_text(q, b)): (W if ALLOW else E).append(f"quote isn't in the checked text: {x[:50]}...")
    for x in new_facts(walk + "\n" + card, checked_text(q, b)):
        (W if ALLOW else E).append(f"'{x}' isn't in the checked text. Take it out, write a small count as a word, or confirm it on Learn and report it")
    return E, W

def view(q, b):
    """One question as its author sees it: the question, the graded answer, and the checked text to take facts from."""
    t = {c["id"]: c["text"] for c in q["choices"]}; img = lambda s: re.sub(r"\]\(assets/", f"]({BANKS / b['code']}/assets/", s)
    L = [f"## {q['id']}  ({q['type']}, {q['verification']})  {q['topic_group']} / {q['topic']}", ""]
    if q.get("case"): L += [f"*Uses the case study `{q['case']}` at the top of this batch.*", ""]
    L += [img(q["stem"]), ""]
    if q["type"] == "matching":
        L += ["Prompts and their graded answers:"] + [f"- {p['text']} → **{t[p['answer']]}**" + (f" (the source's key, also accepted: {t[p['dump_alt']]})" if p.get("dump_alt") else "") for p in q["prompts"]]
        L += ["", "Choices: " + " | ".join(dict.fromkeys(t.values()))]
    elif q["type"] == "ordering":
        seq = sorted((c for c in q["choices"] if c.get("position")), key=lambda c: c["position"])
        L += ["Graded sequence:"] + [f"{c['position']}. {c['text']}" for c in seq] + ["", "Not used: " + (" | ".join(c["text"] for c in q["choices"] if not c.get("position")) or "none")]
        if q.get("dump_alt"): L += ["", "The source's sequence, also accepted: " + " > ".join(t[i] for i in q["dump_alt"])]
    else:
        L += ["Options (✔ = graded answer):"] + [f"- {'✔ ' if c.get('correct') else ''}{c['text']}" + (" (the source's key, also accepted)" if c["id"] in (q.get("dump_alt") or []) else "") for c in q["choices"]]
    if q.get("retired"): L += ["", f"Things have moved on: {q['retired']}"]
    L += ["", "### Checked text: your only source of facts", "", "**Why each option is right or wrong**", ""]
    L += [f"- {c['text']}: {c.get('exp', '')}" for c in q["choices"]]
    L += ["", "**Answer detail**", "", img(q.get("answer", "")), "", "**Current walkthrough**", "", img(q.get("walkthrough", "")), "", "**Current exam section**", "", q.get("exam_technique", "")]
    return "\n".join(L)

def batches(code, size, everything=False):
    b = banks()[code]; BATCHES.mkdir(parents=True, exist_ok=True); NEW.mkdir(parents=True, exist_ok=True)
    rank = {(d["name"], t): (i, j) for i, d in enumerate(b["domains"]) for j, t in enumerate(d["topics"])}
    todo = sorted((q for q in b["questions"] if (everything and q.get("walkthrough") or lesson.shape(q.get("walkthrough"), q.get("exam_technique")) != 2) and not (NEW / f"{q['id']}.md").exists()),
                  key=lambda q: (rank.get((q["topic_group"], q["topic"]), (99, 99)), q.get("case") or "", q["number"]))
    stem = code.replace("-", "")
    first = 1 + max([int(m[1]) for p in list(BATCHES.glob(f"{stem}-r*.md")) + list((REPO / "work" / "reports").glob(f"{stem}-r*.md")) if (m := re.search(r"-r(\d+)$", p.stem))] or [0])
    k = max(1, round(len(todo) / size)) if todo else 0
    for n in range(k):
        part = todo[n * len(todo) // k:(n + 1) * len(todo) // k]; name = f"{stem}-r{first + n:02d}"
        head = [f"# Refine batch {name}: {code} {b['title']}", f"{len(part)} questions: " + " ".join(q["id"] for q in part), "",
                f"Your task is `docs/REFINE.md`. Write `work/refine/<ID>.md` for each question, then run `python3 scripts/grounding/refine.py check " + " ".join(q["id"] for q in part) + "`.",
                "", "Pictures: the checked text already says what each exhibit shows. Open one only if that leaves you unsure."]
        for c in sorted({q["case"] for q in part if q.get("case")}):
            head += ["", f"# Case study `{c}`: {b['cases'][c]['title']}", re.sub(r"\]\(assets/", f"]({BANKS / code}/assets/", b["cases"][c]["body"])]
        (BATCHES / f"{name}.md").write_text("\n".join(head) + "\n\n---\n\n" + "\n\n---\n\n".join(view(q, b) for q in part) + "\n", encoding="utf-8", newline="\n")
    print(f"{code}: {len(todo)} lessons still to refine, {k} batches" + (f" ({stem}-r{first:02d} to {stem}-r{first + k - 1:02d})" if k else ""))

def splice(text, walk, card):
    """A work/out file with new bodies under '### walkthrough' and '### exam'. Everything else stays byte for byte."""
    new, n = re.subn(r"(?ms)^### walkthrough\n.*?^### exam\n.*?^### sources\n", lambda m: f"### walkthrough\n{walk}\n### exam\n{card}\n### sources\n", text)
    if n != 1: raise ValueError("expected '### walkthrough', '### exam' and '### sources', once each and in that order")
    return new

def apply(ids, B, date):
    by = {q["id"]: (q, b) for b in B.values() for q in b["questions"]}; done, bad, touched = [], 0, set()
    for i in ids:
        if i not in by: print(i, "ERR  no such question"); bad += 1; continue
        q, b = by[i]; E, _ = check(i, q, b)
        if E: print(i, "ERR ", E[0], f"(+{len(E) - 1} more)" if len(E) > 1 else ""); bad += 1; continue
        walk, card = read(NEW / f"{i}.md"); out = OUT / f"{i}.md"
        if out.exists(): out.write_text(splice(out.read_text(encoding="utf-8").replace("\r", ""), walk, card), encoding="utf-8", newline="\n")
        elif (q.get("walkthrough"), q.get("exam_technique")) != (walk, card): q.update(walkthrough=walk, exam_technique=card); touched.add(b["code"])
        (NEW / "applied").mkdir(exist_ok=True); (NEW / f"{i}.md").replace(NEW / "applied" / f"{i}.md"); done.append(i)
    for code in sorted(touched):                 # a bank without files in work/ is edited in place, so it moves up a version here
        b = B[code]; b.update(version=b["version"] + 1, updated=date)
        (BANKS / code / f"{code}.json").write_text(json.dumps(b, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"{code}: bank updated in place, now version {b['version']}")
    print(f"{len(done)} applied, {bad} refused." + (" Next: python3 scripts/grounding/merge.py, then the checks in HANDOVER.md." if done else ""))
    return bad

def status(B):
    print("| Subject | Questions | Current shape | Another shape | Waiting in work/refine |\n|---|---|---|---|---|"); T = [0, 0, 0, 0]
    for code, b in B.items():
        s = [lesson.shape(q.get("walkthrough"), q.get("exam_technique")) for q in b["questions"]]
        row = [len(s), s.count(2), len(s) - s.count(2), sum((NEW / f"{q['id']}.md").exists() for q in b["questions"])]
        T = [a + c for a, c in zip(T, row)]; print(f"| {code} | " + " | ".join(map(str, row)) + " |")
    print("| **Total** | " + " | ".join(f"**{x}**" for x in T) + " |")

if __name__ == "__main__":
    cmd, args = (sys.argv[1], [a for a in sys.argv[2:] if a != "--allow-new-facts"]) if len(sys.argv) > 1 else ("", [])
    date = datetime.date.today().isoformat()
    if "--date" in args: i = args.index("--date"); date = args[i + 1]; del args[i:i + 2]
    if cmd == "status": status(banks())
    elif cmd == "batches" and args:
        everything = "--all" in args; args = [a for a in args if a != "--all"]
        batches(args[0], int(args[1]) if len(args) > 1 else SIZE.get(args[0], 20), everything)
    elif cmd in ("check", "apply"):
        B = banks(); by = {q["id"]: (q, b) for b in B.values() for q in b["questions"]}
        ids = args or sorted(p.stem for p in NEW.glob("*.md"))
        if cmd == "apply": sys.exit(bool(apply(ids, B, date)))
        ne = nw = 0
        for i in ids:
            E, W = check(i, *by[i]) if i in by else (["no such question"], [])
            ne += len(E); nw += len(W)
            for x in E: print(i, "ERR ", x)
            for x in W: print(i, "WARN", x)
        print(f"{len(ids)} checked: {ne} errors, {nw} warnings"); sys.exit(bool(ne))
    else: print(__doc__)
