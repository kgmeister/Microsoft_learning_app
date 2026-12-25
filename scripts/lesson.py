#!/usr/bin/env python3
"""The shape of a lesson: the concept walkthrough and the exam card. The rules are in docs/Teaching-model.md, parts 4 and 5.

    problems(q, case)                           -> (errors, warnings) for one bank question
    walk_problems(text, hay)                    -> the walkthrough alone
    card_problems(text, hay, verification)      -> the exam card alone

check_banks.py runs this on every bank, grounding/check_item.py on work/out and grounding/refine.py on work/refine.
Every lesson has this shape since 25 December 2026. The one before it (five sections, five exam paragraphs) is refused."""
import re

WALK_FIRST = "Start here"                                                                            # then "What <X> is", then:
WALK_AFTER = ["How it works", "Don't mix it up with", "Back to this question", "Also tested"]
WALK_NEEDED = ["How it works", "Back to this question"]
BANNED = ["it's important to note", "it is important to note", "one thing to keep in mind", "essentially",
          "in other words", "seamless", "robust", "in conclusion"]
LAYOUT = (r"\b(?:the|this) (?:lesson|walkthrough)\b|\blesson's\b|\bcomparison table\b|\b(?:table|section|sections|mechanism|mechanisms|steps?|list) (?:above|below)\b"
          r"|\b(?:first|second|third|last|next) mechanism\b|\b(?:shown|explained|covered|described) (?:above|below)\b|\bthe decision rule\b")       # the page talking about itself
FILLER = r"\bmove on\b|\bbank (?:it|this|the point)\b"
TIME = r"\b(?:\d+|one|two|ten|twenty|thirty|forty|sixty|ninety)[ -](?:seconds?|minutes?)\b|\ba minute\b|\ba second\b(?! [a-z])"        # "a second route" counts things
LABEL = r"\b[Oo]ptions? [A-H1-9]\b|\b[Cc]hoices? [A-H1-9]\b|\([A-H]\)|\bp\d[a-f]\b|\bc\d\b|\b(?:AZ305|AZ104|AI200|AI103|AB100|AB400|GH600|AZ700|GH300)-\d+"
CARD = re.compile(r"> \*\*(?P<one>[^\n]+?)\*\*[ \t]*\n\s*\n\*\*Clue → answer\*\*[ \t]*\n\s*(?P<clues>(?:- [^\n]+\n)+)\s*\n"
                  r"\*\*First move\.\*\* (?P<move>.+?)\n\s*\n\*\*The trap\.\*\* (?P<trap>.+?)"
                  r"(?:\n\s*\n\*\*In the exam\.\*\* (?P<exam>.+?))?\s*$", re.S)

def plain(s):
    """Roughly what the reader sees: no code blocks, no tags, no markdown marks."""
    return re.sub(r"\s+", " ", re.sub(r"</?(?:q|i|b|code)>|[#*`|>]", "", re.sub(r"```.*?```", " ", s, flags=re.S))).strip()

def norm(s):
    s = re.sub(r"[*`]", "", s.lower())
    for a, b in (("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"')): s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()

def haystack(q, case=""):
    """Every word a lesson may quote in <i>: the stem, its case study, the options and the prompts."""
    return norm(" ".join([q["stem"], case] + [c["text"] for c in q["choices"]] + [p["text"] for p in q.get("prompts") or []]))

def shape(walk, card):
    """2: the current shape. 1: the one before it (five sections, five exam paragraphs). 0: neither."""
    if "#### Back to this question" in (walk or "") or "**Clue → answer**" in (card or ""): return 2
    return 1 if "#### Decision rule" in (walk or "") or "**Spot it.**" in (card or "") else 0

def _text(name, t, hay, E):
    """Rules for any lesson text: the four inline tags, verbatim stem quotes, house style."""
    code = re.sub(r"```.*?```", "", t, flags=re.S)
    for g in ("b", "q", "i", "code"):
        if code.count(f"<{g}>") != code.count(f"</{g}>"): E.append(f"{name}: unbalanced <{g}>")
    if "—" in code: E.append(f"{name}: em-dash found")
    if re.search(r"\s–\s", code): E.append(f"{name}: spaced en-dash found")
    for x in BANNED:
        if re.search(r"\b" + re.escape(x) + r"\b", code, re.I): E.append(f"{name}: banned phrase '{x}'")
    for x in re.findall(LABEL, re.sub(r"`[^`\n]*`", "", code)): E.append(f"{name}: names an option by label: {x}")
    for x in re.findall(r"<q>(.*?)</q>", t, re.S):
        if len(x.split()) > 14: E.append(f"{name}: quote over 14 words: {x[:60]}...")
    if hay is not None:
        for x in re.findall(r"<i>(.*?)</i>", t, re.S):
            if norm(x) not in hay: E.append(f"{name}: <i>{x[:60]}</i> isn't verbatim in the question")

def sections(walk):
    """{heading: body} of a walkthrough, in order."""
    parts = re.split(r"^#### (.+?)[ \t]*$", walk, flags=re.M)
    return {parts[i].strip(): parts[i + 1].strip() for i in range(1, len(parts) - 1, 2)}

def walk_problems(walk, hay=None):
    E, W = [], []
    walk = walk.strip(); _text("walkthrough", walk, hay, E)
    sec = sections(walk); heads = list(sec); rest = heads[2:]
    if not walk.startswith(f"#### {WALK_FIRST}\n") or len(heads) < 2 or not re.match(r"What \S", heads[1]):
        E.append(f"walkthrough must open with '#### {WALK_FIRST}' (the basics, no text before it), then '#### What <X> is'")
    if re.search(r"^(?:#{1,3}|#{5,}) ", re.sub(r"```.*?```", "", walk, flags=re.S), re.M): E.append("walkthrough: only #### headings, no sub-headings")
    odd = [h for h in rest if h not in WALK_AFTER]
    if odd: E.append(f"walkthrough: unknown heading {odd}. After '{WALK_FIRST}' and 'What <X> is' come: {', '.join(WALK_AFTER)}")
    elif rest != [h for h in WALK_AFTER if h in rest]: E.append(f"walkthrough: headings out of order, got {rest}")
    for h in WALK_NEEDED:
        if h not in rest: E.append(f"walkthrough needs '#### {h}'")
    if E and (odd or len(set(WALK_NEEDED) - set(rest))): return E, W
    how = sec.get("How it works", "")
    steps, paras = len(re.findall(r"^\d+\. ", how, re.M)), len([p for p in re.split(r"\n\s*\n", re.sub(r"```.*?```", "", how, flags=re.S)) if p.strip()])
    if not (2 <= steps <= 6 or (steps == 0 and 2 <= paras <= 5)): E.append(f"'How it works' needs 2-6 numbered steps or 2-5 short paragraphs (found {steps} steps, {paras} paragraphs)")
    for name in (WALK_FIRST, heads[1] if len(heads) > 1 else ""):
        if name and len(plain(sec.get(name, ""))) < 220: W.append(f"'{name}' is thin: a beginner needs the idea explained, not only named")
    if steps and len(plain(how)) / steps < 150: W.append("'How it works' is thin: each step says what happens and why it matters")
    mix = sec.get("Don't mix it up with")
    if mix is not None:
        rows = len(re.findall(r"^- \*\*", mix, re.M))
        if not (2 <= rows <= 5 or ("|" in mix and rows == 0)): E.append("\"Don't mix it up with\" needs 2-5 bullets with bold leads, or one small table")
    back = sec.get("Back to this question", "")
    if "<i>" not in back: E.append("'Back to this question' must quote the question's own words in <i>")
    if len(plain(back)) > 1100: E.append(f"'Back to this question' is {len(plain(back))} characters: read the clues, name the answer, stop (cap 1100)")
    if len(plain(back)) < 200: W.append("'Back to this question' is thin: read the clues one at a time and say what each rules out")
    also = sec.get("Also tested")
    if also is not None:
        lines = [x for x in also.split("\n") if x.strip()]
        if not 1 <= len(lines) <= 4 or any(not x.startswith("- **") for x in lines): E.append("'Also tested' is 1-4 bullets, each with a bold lead")
    tables = re.findall(r"^\|[-: |]+\|\s*$", walk, re.M)
    if len(tables) > 1: E.append("walkthrough: at most one table")
    if any(t.count("|") > 4 for t in tables): W.append("walkthrough: a table with more than 3 columns is hard to read on a phone")
    if len(re.findall(r"<q>", walk)) > 1: E.append("walkthrough: at most one <q> quote")
    if re.search(LAYOUT, re.sub(r"<i>.*?</i>", "", walk, flags=re.S), re.I): E.append("walkthrough talks about its own layout (\"the table below\", \"this lesson\"): teach the subject instead")
    L = len(plain(walk))
    if L > 5400: E.append(f"walkthrough is {L} characters (cap 5400): cut what this question doesn't need")
    elif L > 4600: W.append(f"walkthrough is long, {L} characters")
    if L < 2400: W.append(f"walkthrough is thin, {L} characters: it has to teach, so explain the basics and the reasons")
    body = re.sub(r"```.*?```", "", walk, flags=re.S)
    for p in re.split(r"\n\s*\n|\n(?=- |\d+\. )", body):
        p = p.strip()
        if p.startswith(("|", "####")): continue
        if len(plain(p)) > 480: W.append(f"paragraph of {len(plain(p))} characters: {plain(p)[:45]}...")
        for s in re.split(r"(?<=[.!?])\s+", plain(p)):
            if len(s.split()) > 32: W.append(f"sentence of {len(s.split())} words: {s[:45]}...")
    terms = sum(len(re.findall(r"\*\*[^*\n]+\*\*", re.sub(r"^(?:- |\d+\. )\*\*[^*\n]+\*\*", "", x))) for x in body.split("\n"))     # a list item's bold lead isn't a term
    if terms > 8: W.append(f"{terms} bold terms in running text: a beginner takes in about six new terms a lesson")
    return E, W

def card_problems(card, hay=None, verification=None):
    E, W = [], []
    card = card.strip(); _text("exam card", card, hay, E)
    m = CARD.match(card)
    if not m:
        return E + ["exam card must be: '> **one line to remember**', '**Clue → answer**' with 2-4 '- clue → **answer**' lines, "
                    "'**First move.** ...', '**The trap.** ...' (and '**In the exam.** ...' on a disputed or two-answer question)"], W
    one, move, trap, exam = m["one"].strip(), m["move"].strip(), m["trap"].strip(), (m["exam"] or "").strip()
    clues = [x[2:].strip() for x in m["clues"].strip().split("\n")]
    for name, v in (("First move", move), ("The trap", trap), ("In the exam", exam)):
        if re.search(r"\n\s*\n|^\*\*|\n- ", v, re.M): E.append(f"exam card: '{name}' is one short paragraph")
    if not 2 <= len(clues) <= 4: E.append(f"exam card: 2-4 clue lines, found {len(clues)}")
    for i, c in enumerate(clues):
        if not re.search(r"\S → \*\*[^*].*\*\*$", c): E.append(f"exam card: a clue line reads 'clue → **answer**', got: {c[:60]}")
        n = len(plain(c))
        if n > 150: E.append(f"exam card: clue line of {n} characters (cap 150)")
        elif n > 110: W.append(f"exam card: clue line of {n} characters, aim for under 110")
    if clues and "<i>" not in clues[0]: E.append("exam card: the first clue line quotes this question's own words in <i>")
    if "<q>" in card: E.append("exam card: no <q> quotes, the card is your own words")
    n = len(plain(one))
    if n > 140: E.append(f"exam card: the line to remember is {n} characters (cap 140)")
    elif n > 110: W.append(f"exam card: the line to remember is {n} characters, aim for under 110")
    if not re.search(r"[.?!]$", plain(one)): E.append("exam card: the line to remember is a full sentence")
    if re.match(r"(?:An?|This|The) (?:\S+ ){0,5}(?:question|series|stem|scenario)\b", one): W.append("exam card: the line to remember states the rule, it doesn't describe the question")
    for name, v, soft, hard in (("First move", move, 200, 280), ("The trap", trap, 230, 320), ("In the exam", exam, 230, 320)):
        n = len(plain(v))
        if n > hard: E.append(f"exam card: '{name}' is {n} characters (cap {hard})")
        elif n > soft: W.append(f"exam card: '{name}' is {n} characters, aim for under {soft}")
    own = re.sub(r"<i>.*?</i>", "", card, flags=re.S)
    if re.search(FILLER, own, re.I): E.append("exam card: no 'move on' or 'bank it': every line is something to do or to know")
    if re.search(TIME, own, re.I): W.append("exam card: a time cue. Keep it only if the time is part of the subject")
    if verification in ("dual-accepted", "disputed") and not exam: E.append(f"exam card: a {verification} question needs '**In the exam.**': which answer to choose in the real exam")
    L = len(plain(card))
    if L > 800: E.append(f"exam card is {L} characters (cap 800)")
    elif L > 680: W.append(f"exam card is long, {L} characters")
    if L < 250: W.append(f"exam card is thin, {L} characters")
    return E, W

def answer_problems(q, walk, card):
    """A lesson has to land on the graded answer. Checked where a program can tell: Yes/No questions, and a single answer."""
    E, W = [], []
    right = [c["text"].strip() for c in q["choices"] if c.get("correct")]
    m = CARD.match(card.strip()); first = re.search(r"→ \*\*(.+)\*\*$", m["clues"].strip().split("\n")[0]) if m else None
    back = plain(sections(walk.strip()).get("Back to this question", ""))
    if q.get("type") == "yes-no" and len(right) == 1 and right[0].lower() in ("yes", "no", "true", "false"):
        if first and not re.match(re.escape(right[0]) + r"\b", first[1].strip(" `"), re.I): E.append(f"exam card: this question's answer is {right[0]}, and the first clue line ends on '{first[1]}'")
        if not re.search(r"\b" + re.escape(right[0]) + r"\b", back): W.append(f"'Back to this question' never says the answer ({right[0]})")
    elif q.get("type") == "single-select" and len(right) == 1 and first:
        words = lambda s: set(re.findall(r"[a-z0-9]{4,}", s.lower()))
        if words(right[0]) and not words(right[0]) & words(first[1]): W.append(f"exam card: the first clue line ends on '{first[1]}', which shares no word with the graded option. Check that it names the right answer")
    return E, W

def problems(q, case=""):
    """Errors and warnings for one bank question's lesson. A question kept out of quizzes may have none."""
    walk, card = q.get("walkthrough") or "", q.get("exam_technique") or ""
    s = shape(walk, card)
    if s != 2: return (["the lesson isn't in the current shape: docs/Teaching-model.md, parts 4 and 5"] if walk or card else []), []
    hay = haystack(q, case)
    E1, W1 = walk_problems(walk, hay); E2, W2 = card_problems(card, hay, q.get("verification")); E3, W3 = answer_problems(q, walk, card)
    return E1 + E2 + E3, W1 + W2 + W3
