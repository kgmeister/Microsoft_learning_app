#!/usr/bin/env python3
"""Question_banks/ -> "Question Master List.xlsx": every question in one workbook, laid out like the PL-400 master list.

    python scripts/master_list.py [OUT.xlsx]       (needs: pip install openpyxl)

Overview, one sheet per subject (sorted by exam topic) and a summary by topic. Two columns tag the case-study questions:
"Case study" says Yes or No, "Case study name" says which one. Run it again after merge.py. It's made from the banks, so
don't type in it: the next run replaces the file. Answers are left out on purpose."""
import json, math, re, sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo
sys.path.insert(0, str(Path(__file__).parent))
from subjects import SUBJECTS
ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "Question Master List.xlsx"
FIRST = ["AB-100", "AI-103"]                                   # study priority; the other subjects follow
STATUS = {"confirmed": "Verified on Learn", "dual-accepted": "Two answers accepted", "disputed": "Disputed", "corrected": "Corrected", "learn-keyed": "Answered from Learn", "practice": "Practice question"}
COLS = [("Topic group", 34), ("Topic", 30), ("Q#", 7), ("Type", 14), ("Source", 24), ("Case study", 12), ("Case study name", 24),
        ("Answer status", 20), ("Full lesson", 11), ("Question", 90), ("Microsoft Learn page", 46), ("All sources", 60)]
N = {n: i for i, (n, w) in enumerate(COLS, 1)}                 # a column's number by its header, so a new column can't break a formula
ref = lambda code, name, last: f"'{code}'!${get_column_letter(N[name])}$2:${get_column_letter(N[name])}${last}"   # that column on a subject's sheet
TINTS = ["E2EFDA", "FFF2CC", "DDEBF7", "FCE4D6", "EAD1DC", "EDEDED"]
CASE_TINT = "E4DFEC"                                           # the two case-study cells of a case-study question
F = lambda **k: Font(name="Arial", size=10, **k)
fill = lambda c: PatternFill("solid", fgColor=c)
LINE = Border(*[Side(style="thin", color="D9D9D9")] * 4)
TOP = Alignment(vertical="top", wrap_text=True)

def head(ws, names, row=1):
    for i, (n, w) in enumerate(names, 1):
        c = ws.cell(row, i, n); c.font = F(bold=True, color="FFFFFF"); c.fill = fill("1F3864"); c.border = LINE
        c.alignment = Alignment(vertical="center", wrap_text=True); ws.column_dimensions[get_column_letter(i)].width = w

def text(c, v):                                                # a question may start with "=": never a formula
    c.value = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", str(v)); c.data_type = "s"

def plain(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "[picture: see the app]", s)
    s = re.sub(r"```\w*\n?", "", s).replace("**", "").replace("`", "")
    return re.sub(r"\n{2,}", "\n", s).strip()

def source(o):                                                 # "Exam bank #4, Exam bank #9" -> "Exam bank #4, #9"
    out, last = [], None
    for x in o:
        k, n = x.rsplit(" ", 1); out.append(n if k == last else x); last = k
    return ", ".join(out)

wb = Workbook(); over = wb.active; over.title = "Overview"; topics = []
banks = {p.parent.name: json.loads(p.read_text(encoding="utf-8")) for p in (ROOT / "Question_banks").glob("*/*.json")}
order = [c for c in FIRST if c in banks] + [c for c in SUBJECTS if c in banks and c not in FIRST]
for code in order:
    b = banks[code]; ws = wb.create_sheet(code); head(ws, COLS); ws.row_dimensions[1].height = 24
    doms = [d["name"] for d in b["domains"]]; tops = {(d["name"], t): i for d in b["domains"] for i, t in enumerate(d["topics"])}
    qs = sorted(b["questions"], key=lambda q: (doms.index(q["topic_group"]), tops[q["topic_group"], q["topic"]], q["number"]))
    for r, q in enumerate(qs, 2):
        src, stem, origin = q.get("sources") or [], plain(q["stem"]), source(q["origin"])
        case, page = b["cases"][q["case"]]["title"] if q.get("case") else "", src[0]["title"] if src else ""
        vals = [q["topic_group"], q["topic"], q["number"], q["type"], origin, "Yes" if case else "No", case,
                STATUS.get(q["verification"], q["verification"]), "Yes" if q.get("walkthrough") else "No", stem,
                page, "\n".join(f"{s['title']} | {s['url']}" for s in src)]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i)
            if i == N["Q#"]: c.value = v
            else: text(c, v)
            c.font, c.border, c.alignment = F(), LINE, Alignment(vertical="top", horizontal="center") if i in (N["Q#"], N["Case study"], N["Full lesson"]) else TOP
        for n in ("Topic group", "Topic"): ws.cell(r, N[n]).fill = fill(TINTS[doms.index(q["topic_group"]) % len(TINTS)])
        if case:
            for n in ("Case study", "Case study name"): ws.cell(r, N[n]).fill = fill(CASE_TINT)
        if q["verification"] in ("disputed", "dual-accepted", "corrected"): ws.cell(r, N["Answer status"]).fill = fill("FFE699" if q["verification"] == "disputed" else "BDD7EE")
        if src: ws.cell(r, N["Microsoft Learn page"]).hyperlink = src[0]["url"]; ws.cell(r, N["Microsoft Learn page"]).font = F(color="0563C1", underline="single")
        lines = lambda s, w: sum(max(1, math.ceil(len(x) / w)) for x in s.split("\n"))
        ws.row_dimensions[r].height = min(300, 13 * max(lines(stem, 92), lines(origin, 23), lines(q["topic_group"], 33), lines(q["topic"], 29), lines(page, 44), lines(case, 23), 2) + 4)
    last = len(qs) + 1; ws.freeze_panes = "D2"
    t = Table(displayName="Q_" + code.replace("-", "_"), ref=f"A1:{get_column_letter(len(COLS))}{last}"); t.tableStyleInfo = TableStyleInfo(name=None, showRowStripes=False); ws.add_table(t)
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0; ws.sheet_properties.pageSetUpPr.fitToPage = True; ws.print_title_rows = "1:1"
    topics += [(code, d["name"], d["weight"], tp, last) for d in b["domains"] for tp in d["topics"]]

o = [("Subject", 12), ("Exam", 50), ("Certification", 46), ("Questions", 11), ("Full lessons", 13), ("Lessons done", 13), ("Two answers accepted", 13), ("Disputed", 11),
     ("Case-study questions", 12), ("Bank version", 10), ("Updated", 13)]
head(over, o); over.row_dimensions[1].height = 30
for r, code in enumerate(order, 2):
    b, n = banks[code], len(banks[code]["questions"]) + 1; rng = lambda name: ref(code, name, n)
    row = [code, b["title"], b["cert"], f"=COUNT({rng('Q#')})", f'=COUNTIF({rng("Full lesson")},"Yes")', f"=IF(D{r}=0,0,E{r}/D{r})",
           f'=COUNTIF({rng("Answer status")},"{STATUS["dual-accepted"]}")', f'=COUNTIF({rng("Answer status")},"{STATUS["disputed"]}")',
           f'=COUNTIF({rng("Case study")},"Yes")', b["version"], b["updated"]]
    for i, v in enumerate(row, 1): c = over.cell(r, i, v); c.font, c.border, c.alignment = F(), LINE, Alignment(vertical="center", wrap_text=True, horizontal="center" if i > 3 else None)
    over.cell(r, 1).hyperlink = f"#'{code}'!A1"; over.cell(r, 1).font = F(color="0563C1", underline="single"); over.cell(r, 6).number_format = "0%"
r = len(order) + 2
for i, v in enumerate(["Total", None, None, *[f"=SUM({c}2:{c}{r-1})" for c in "DE"], f"=IF(D{r}=0,0,E{r}/D{r})", *[f"=SUM({c}2:{c}{r-1})" for c in "GHI"], None, None], 1):
    c = over.cell(r, i, v); c.font, c.border, c.fill = F(bold=True), LINE, fill("EDEDED")
over.cell(r, 6).number_format = "0%"; over.freeze_panes = "A2"
for i, s in enumerate(["Made from Question_banks/ by scripts/master_list.py. Run it again after a change: anything typed here is lost.",
                       "Click a subject to open its sheet. Q# is the number the app uses. Answers are left out so you can use this list to study.",
                       "Yellow status: disputed. Blue status: two answers accepted, or corrected. OWNER-REVIEW.md gives the reasons.",
                       "Case studies: filter \"Case study\" on Yes for all of them, or \"Case study name\" for the sets you want."], r + 2):
    over.cell(i, 1, s).font = F(italic=True, color="595959")

ws = wb.create_sheet("Summary by topic"); head(ws, [("Subject", 12), ("Topic group", 56), ("Exam weight", 13), ("Topic", 44), ("Questions", 11), ("Full lessons", 13)]); ws.freeze_panes = "A2"
for r, (code, g, w, tp, n) in enumerate(topics, 2):
    crit = f"{ref(code, 'Topic group', n)},B{r},{ref(code, 'Topic', n)},D{r}"
    for i, v in enumerate([code, g, w, tp, f"=COUNTIFS({crit})", f"=COUNTIFS({crit},{ref(code, 'Full lesson', n)},\"Yes\")"], 1): c = ws.cell(r, i, v); c.font, c.border = F(), LINE
    if order.index(code) % 2 == 0:
        for i in range(1, 7): ws.cell(r, i).fill = fill("F2F2F2")
r = len(topics) + 2
for i, v in enumerate(["Total", None, None, None, f"=SUM(E2:E{r-1})", f"=SUM(F2:F{r-1})"], 1): c = ws.cell(r, i, v); c.font, c.border, c.fill = F(bold=True), LINE, fill("EDEDED")
ws.auto_filter.ref = f"A1:F{r-1}"
for s in (over, ws): s.page_setup.orientation = "landscape"; s.page_setup.fitToWidth, s.page_setup.fitToHeight = 1, 0; s.sheet_properties.pageSetUpPr.fitToPage = True
wb.save(OUT); print(OUT.name, sum(len(b["questions"]) for b in banks.values()), "questions,", len(order), "subjects")
