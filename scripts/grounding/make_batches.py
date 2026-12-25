#!/usr/bin/env python3
"""work/raw/*.json -> work/batches/<name>.md: the questions nobody has checked yet, related ones together, so an author
can reuse the pages they read. Ten to a batch: each gets the full lesson (docs/BRIEF.md).

    make_batches.py [SUBJECT FIRST_NUMBER]

For lessons that only need the current shape, see refine.py."""
import json, re
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from items import RAW, REPO, source_key, texts
import numpy as np
import sys
ONLY, START = (sys.argv[1], int(sys.argv[2])) if len(sys.argv) > 2 else (None, 1)       # e.g. AZ-104 11: only this subject, first batch b11
SIZE = 10
def chain(qs):                      # greedy nearest neighbour: similar questions end up side by side
    t = [" ".join([q["stem"][-600:], " ".join(c["text"] for c in q["choices"])] * 1 + [texts(q, source_key(q))] * 2) for q in qs]
    X = TfidfVectorizer(stop_words="english", sublinear_tf=True, ngram_range=(1, 2), min_df=1).fit_transform(t)
    S = (X @ X.T).toarray(); left = set(range(len(qs))); cur = 0; order = []
    while left:
        order.append(cur); left.discard(cur)
        if left: cur = max(left, key=lambda j: S[cur, j] + .5 * max(S[k, j] for k in order[-4:]))
    return [qs[i] for i in order]
def view(q, b):
    L = [f"## {q['id']}  ({q['type']})", f"Key from: `{q['key_source']}`", ""]
    if q.get("case"): L += [f"*Uses the case study `{q['case']}` at the top of this batch.*", ""]
    L += [re.sub(r"\]\(assets/", f"]({REPO}/legacy/question-bank-sources/{b['code']}/assets/", q["stem"]), "", "Options:"]
    L += [f"- `{c['id']}`{' (for ' + c['for'] + ')' if c.get('for') else ''} {c['text']}" for c in q["choices"]]
    if q["type"] == "matching":
        L += ["", "Prompts and the source's key:"] + [f"- `{p['id']}` {p['text']} -> `{p['answer']}`" for p in q["prompts"]]
    else: L += ["", "The source's key: " + (" > " if q["type"] == "ordering" else ", ").join(f"`{x}`" for x in source_key(q))]
    if q.get("_notes"): L += ["", "Notes:"] + [f"- {n}" for n in q["_notes"]]
    return "\n".join(L)
out = REPO / "work/batches"; out.mkdir(exist_ok=True); n = 0
for f in sorted(RAW.glob("*.json")):
    if ONLY and f.stem != ONLY: continue
    b = json.loads(f.read_text(encoding="utf-8"))
    qs = [q for q in b["questions"] if not (REPO / "work/out" / f"{q['id']}.md").exists()]
    if not qs: continue
    qs = chain(qs); k = max(1, round(len(qs) / SIZE))
    for i in range(k):
        part = qs[i * len(qs) // k:(i + 1) * len(qs) // k]; name = f"{b['code'].replace('-', '')}-b{i+START:02d}"
        head = [f"# Batch {name}: {b['code']} {b['title']}", f"{len(part)} questions: " + " ".join(q["id"] for q in part), "", "Topic pairs (topic_group / topic):"]
        head += [f"- {d['name']} / {t}" for d in b["domains"] for t in d["topics"]]
        for c in sorted({q["case"] for q in part if q.get("case")}):
            head += ["", f"# Case study `{c}`: {b['cases'][c]['title']}", re.sub(r"\]\(assets/", f"]({REPO}/legacy/question-bank-sources/{b['code']}/assets/", b["cases"][c]["body"])]
        (out / f"{name}.md").write_text("\n".join(head) + "\n\n---\n\n" + "\n\n---\n\n".join(view(q, b) for q in part) + "\n", encoding="utf-8"); n += 1
print(n, "batches")
