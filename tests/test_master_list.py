"""The master list: its case-study columns say what the banks say, and every formula points at the column it names."""
import json, re, subprocess, sys
from pathlib import Path
import pytest
openpyxl = pytest.importorskip("openpyxl")
ROOT = Path(__file__).resolve().parents[1]

@pytest.fixture(scope="module")
def book(tmp_path_factory):
    out = tmp_path_factory.mktemp("list") / "list.xlsx"
    subprocess.run([sys.executable, str(ROOT / "scripts/master_list.py"), str(out)], check=True, capture_output=True)
    return openpyxl.load_workbook(out)

@pytest.mark.parametrize("f", sorted((ROOT / "Question_banks").glob("*/*.json")), ids=lambda f: f.stem)
def test_case_study_columns(book, f):
    b = json.loads(f.read_text(encoding="utf-8")); ws = book[f.stem]; col = {c.value: c.column - 1 for c in ws[1]}
    want = {q["number"]: b["cases"][q["case"]]["title"] if q.get("case") else None for q in b["questions"]}
    got = {r[col["Q#"]]: (r[col["Case study"]], r[col["Case study name"]]) for r in ws.iter_rows(min_row=2, values_only=True)}
    assert got == {n: ("Yes", t) if t else ("No", None) for n, t in want.items()}

def test_formulas_follow_their_columns(book):
    """A formula names a sheet and a column letter. The header up there has to be the one the formula counts."""
    counts = {"Questions": {"Q#"}, "Full lessons": {"Full lesson"}, "Two answers accepted": {"Answer status"}, "Disputed": {"Answer status"}, "Case-study questions": {"Case study"}}
    heads = lambda v: {book[code][f"{letter}1"].value for code, letter in re.findall(r"'([A-Z]{2}-\d{3})'!\$([A-Z]+)\$2", str(v))}
    over = book["Overview"]; names = [c.value for c in over[1]]; seen = 0
    for row in over.iter_rows(min_row=2):
        if row[0].value not in book.sheetnames: continue
        for name, want in counts.items(): assert heads(row[names.index(name)].value) == want, (row[0].value, name)
        seen += 1
    assert seen == len(list((ROOT / "Question_banks").glob("*/*.json")))
    for row in book["Summary by topic"].iter_rows(min_row=2):
        if row[0].value in book.sheetnames: assert heads(row[4].value) == {"Topic group", "Topic"} and heads(row[5].value) == {"Topic group", "Topic", "Full lesson"}
