"""Readers for the raw question-bank files in legacy/question-bank-sources/.

Every practice set was transcribed in a slightly different markdown layout. parse_md() reads all of them into one
plain record per question:

    src, n            file label ("AZ-305 set 3") and the question number in it
    kind              single | multi | truefalse | match | malformed
    stem              question text (markdown)
    options, correct  option texts, and the texts of the correct ones          (single, multi, truefalse)
    items, choices, pairs   left side, right side, {item: choice}              (match)
    combos            the portal's own "1-B, 2-A, ..." options, when that is how it asked a matching question
    case, notes, key  shared case study, transcription notes, where the answer comes from
"""
import re
from pathlib import Path

HEADING = re.compile(r"^(?:#{2,3} (?:Question )?(\d+)/60|## Q(\d+))\b(.*)$", re.M)
OPT_NUM = re.compile(r"^\s*(\d+)\.\s+(.*\S)\s*$")
OPT_BUL = re.compile(r"^\s*-\s+(?:\[[ xX]\]\s+)?(.*\S)\s*$")
COMBO = re.compile(r"^\d-[A-Za-z]\b")
INSTR = re.compile(r"^(select the correct response(\(s\))?:?|match each item to a choice:?|1 point)$", re.I)
LABEL = re.compile(r"^(?:- )?(?:\*\*)?(Type|Instruction line|Instruction|Case study|Question text|Question|Statement|Stem|"
                   r"Options[^:*]*|Items|Choices|Column A|Column B|Correct answers?[^:*]*|Correct matches|Mapping|"
                   r"Notes?(?: \(sic\))?|Portal notes?|Typo \(sic\)|Verify|Flag for the question bank|Flag|Source|"
                   r"Answer source|Difference from my answer|Portal results screen[^:*]*|Result screen[^:*]*)"
                   r"(?:\*\*:|:\*\*|:)\s*(.*)$")

def clean(s):
    return re.sub(r"[ \t]+\n", "\n", s.replace("\r", "")).strip()

def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[–—−]", "-", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def _split(text):
    marks = list(HEADING.finditer(text))
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        yield int(m.group(1) or m.group(2)), text[m.end():end]      # a heading may end in "(repeat of 1/60)"

def _sections(body):
    """[(label, [lines])] in order; label '' is text that belongs to no label (usually the stem)."""
    out, cur, fence, col = [("", [])], None, False, False
    for line in body.split("\n"):
        if line.strip().startswith("```"):
            fence = not fence
            continue
        if line.strip() == "---":
            continue
        m = LABEL.match(line.strip()) if not (fence and not re.match(r"^Column [AB]:", line.strip())) else None
        if m and not (m.group(1) in ("Statement", "Question") and not line.lstrip("- ").startswith("**")):
            name = m.group(1)
            name = ("Correct" if name.startswith("Correct") else "Options" if name.startswith("Options") else name)
            out.append((name, [m.group(2)] if m.group(2) else []))
            if name == "Correct":
                out[-1] = ("Correct" + (" (portal key)" if "portal" in line.split(":")[0].lower() else ""), out[-1][1])
        else:
            out[-1][1].append(line)
    return out

def _list(lines):
    got = []
    for l in lines:
        m = OPT_NUM.match(l) or OPT_BUL.match(l)
        if m:
            got.append(m.group(m.lastindex))
    return got

def _lettered(lines):
    """Column B: {letter: text}"""
    return {m.group(1).upper(): m.group(2).strip() for l in lines
            if (m := re.match(r"^\s*(?:-\s+)?([A-Za-z])\.\s+(.*\S)", l))}

def _numbered(lines):
    return {m.group(1): m.group(2).strip() for l in lines if (m := re.match(r"^\s*(?:-\s+)?(\d)\.\s+(.*\S)", l))}

def parse_question(n, body, src):
    q = {"src": src, "n": n, "notes": [], "case": None, "combos": None}
    secs = _sections(body)
    stem, options, items, choices, colA, colB, correct, ticked = [], [], [], [], {}, {}, [], []
    after_options = False
    key_label = ""
    typ = ""
    for name, lines in secs:
        text = clean("\n".join(lines))
        if name == "":
            # stem text, possibly with a bare option list under "Select the correct response:"
            block, opts = [], []
            seen_instr = False
            for l in lines:
                if INSTR.match(l.strip()):
                    if not l.strip().lower().startswith("1 point"):
                        seen_instr = True; typ = typ or l.strip()
                    continue
                if re.match(r"^\s*-\s+\[[ xX]\]", l):
                    opts.append(OPT_BUL.match(l).group(1))
                    if re.match(r"^\s*-\s+\[[xX]\]", l): ticked.append(opts[-1])
                elif seen_instr and (OPT_NUM.match(l) or OPT_BUL.match(l)):
                    opts.append((OPT_NUM.match(l) or OPT_BUL.match(l)).groups()[-1])
                else:
                    block.append(l)
            stem.append("\n".join(block)); options += opts
        elif name == "Type":
            typ = text.split("\n")[0]; rest = "\n".join(lines[1:])
            ls = []
            for l in rest.split("\n"):          # AZ-305 set 2: "- [x] option" lines straight after the text
                if re.match(r"^\s*-\s+\[[ xX]\]", l):
                    options.append(OPT_BUL.match(l).group(1))
                    if re.match(r"^\s*-\s+\[[xX]\]", l): ticked.append(options[-1])
                else:
                    ls.append(l)
            stem.append("\n".join(ls))
        elif name in ("Instruction", "Instruction line"):
            q["instruction"] = lines[0] if lines else ""
            stem.append("\n".join(lines[1:]))
        elif name == "Case study":
            q["case"] = lines[0]; stem.append("\n".join(lines[1:]))
        elif name in ("Question text", "Question", "Stem", "Statement"):
            stem.append("\n".join(lines))
        elif name == "Options":
            options += _list(lines); after_options = True
        elif name == "Items":
            items = _list(lines)
        elif name == "Choices":
            choices = _list(lines)
        elif name == "Column A":
            colA = _numbered(lines)
        elif name == "Column B":
            colB = _lettered(lines)
            opts, seen = [], False           # set 1 of AI-200: the options follow Column B
            for l in lines:
                if INSTR.match(l.strip()): seen = True; typ = typ or l.strip()
                elif seen and OPT_BUL.match(l): opts.append(OPT_BUL.match(l).group(1))
            options += opts
        elif name.startswith("Correct"):
            if not correct:                      # a portal screen quoted further down repeats the label
                correct = lines; key_label = name
        elif name in ("Mapping",):
            pass
        elif name.startswith("Portal results") or name.startswith("Result screen"):
            q["portal_screen"] = text
        elif text:
            q["notes"].append((name, re.sub(r"\s*\n\s*", " ", text)))
    # AB-100 / AI-103 / AZ-104 / GH-600 set 2: options are a numbered list at the end of the stem text
    stem_text = clean("\n".join(stem))
    if not options and not items and not choices:
        ls = stem_text.split("\n")
        i = len(ls)
        while i > 0 and (OPT_NUM.match(ls[i - 1]) or not ls[i - 1].strip()):
            i -= 1
        options = _list(ls[i:]); stem_text = clean("\n".join(ls[:i]))
    q["stem"] = stem_text
    q["raw_type"] = typ
    q["key"] = "portal" if "portal key" in key_label or any("portal key" in t.lower() and k == "Answer source"
                                                             for k, t in q["notes"]) else "own"
    ctext = clean("\n".join(correct))
    if items:
        q["kind"] = "match"; q["items"] = items; q["choices"] = choices
        q["pairs"] = _pairs(ctext, items, choices)
        return q
    q["options"] = options
    q["correct"] = _correct(ctext, options, ticked)
    if colA and colB:
        q["kind"] = "match"
        q["combos"] = options
        q["combo_key"] = q["correct"][0] if len(q["correct"]) == 1 else None
        q["items"] = [colA[k] for k in sorted(colA)]
        q["choices"] = [colB[k] for k in sorted(colB)]
        mp = dict(re.findall(r"(\d)-([A-Za-z])", q["combo_key"] or ""))
        q["pairs"] = {colA[k]: colB[v.upper()] for k, v in mp.items()}
        return q
    low = typ.lower()
    if "malformed" in low or "checkbox format as displayed" in low:
        q["kind"] = "malformed"
    elif {norm(o) for o in options} == {"true", "false"}:
        q["kind"] = "truefalse"
    elif "multi" in low or "response(s)" in low:
        q["kind"] = "multi"
    else:
        q["kind"] = "single"
    return q

def _pairs(ctext, items, choices):
    pairs = {}
    for l in ctext.split("\n"):
        l = re.sub(r"^\s*-\s*", "", l).strip()
        l = re.sub(r"^Item \d+, ", "", l)
        for it in sorted(items, key=len, reverse=True):
            m = re.match(re.escape(it) + r"\s*(?:→|:)\s*(?:Choice \d+, )?(.*)$", l)
            if m:
                hit = [c for c in choices if c == m.group(1).strip()] or [c for c in choices if norm(c) == norm(m.group(1))]      # exact first: "Copilot Pro" and "Copilot Pro+"
                pairs[it] = hit[0] if hit else "??" + m.group(1)
                break
    return pairs

def _correct(ctext, options, ticked):
    first = ctext.split("\n")[0]
    m = re.match(r"^(?:Select )?options?\s+([\d ,and]+)", first, re.I)
    if m:
        return [options[int(k) - 1] for k in re.findall(r"\d+", m.group(1))]
    rows = re.findall(r"^\s*-\s+Option (\d+): (.*\S)", ctext, re.M)          # AZ-700: "- Option 2: its text"
    if rows:
        for k, text in rows:
            if norm(options[int(k) - 1]) != norm(text): raise ValueError(f"option {k} is {options[int(k) - 1]!r}, the key says {text!r}")
        return [options[int(k) - 1] for k, _ in rows]
    if ticked:
        return ticked
    if (m := re.search(r"In on-screen order these are Options ([\d ,and]+)", ctext)):
        return [options[int(k) - 1] for k in re.findall(r"\d+", m.group(1))]
    listed = [norm(x) for x in _list(ctext.split("\n"))] or [norm(first)]
    hit = [o for o in options if norm(o) in listed]
    if not hit:
        hit = [o for o in options if norm(o) and norm(first).startswith(norm(o))]
    return hit

def parse_md(path, label):
    text = Path(path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    return [parse_question(n, body, label) for n, body in _split(text)], text
