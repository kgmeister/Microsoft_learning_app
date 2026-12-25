# Handover

Read this first, then `STATUS.md` (how far things are, what's next) and `README.md` (for users). How explanations are
written is in `docs/`. What changed and when is in `CHANGELOG.md`. Keep all of them current: add a dated entry at the top
of `CHANGELOG.md` with every change.

## What this is

Cert Quiz: one quiz app for several certifications. Interface and quiz behaviour come from the PL-400 quiz app
(`SG_GECO-AI_PL-400-quizapp`), packaging and update logic from `Folder_and_media_processing`.

## Where things are

| Path | What |
|---|---|
| `Question_banks/<CODE>/` | `<CODE>.json` and `assets/`: what the app reads and what a release ships |
| `src/` | the app: a small Python server (standard library only) and the page in `src/web/` |
| `docs/` | how explanations are written: `Teaching-model.md` (the contract), `exemplar.md` (one finished question), `BRIEF.md` (new questions), `REFINE.md` (rewriting lessons in bulk) |
| `scripts/` | bank checks (`check_banks.py`, `lesson.py`), reports (`owner_review.py`, `master_list.py`), release (`make_manifest.py`, `make_portable.py`), the one-time importers |
| `scripts/grounding/` | the authoring pipeline: `make_batches.py`, `check_item.py`, `merge.py`, `refine.py`, `progress.py` |
| `work/` | the pipeline's files. In git: `raw/`, `out/`, `fixes.json` and `reports/` (what each author batch said, the fixes made since, `authors-notes.md` for the owner). Made again when needed: `batches/`, `refine/` |
| `legacy/` | the original question files and pictures the banks were made from |
| `tests/` | `python -m pytest` (`pip install -r requirements-dev.txt`, then `playwright install chromium`) |
| `OWNER-REVIEW.md`, `Question Master List.xlsx` | reports made from the banks. Don't type in them: the next run replaces them |

## Design decisions

- **One interface, one backend.** The page (`src/web/`) is plain HTML/CSS/JS. `src/server.py` serves it on 127.0.0.1 with
  Python's standard library only. A PC shows it in a Chromium app window; the APK runs the same server inside Flet and
  shows it in a web view (Flet's WebView doesn't exist on Windows or Linux, which is why the PC doesn't use Flet).
- **No packages on a PC.** Portable builds carry a bare Python. Don't add a dependency without a strong reason.
- **State lives in `data/state.json`**, not in the browser, so it travels with the portable folder.
- **A bank is one JSON file** plus `assets/`. Text fields are markdown with four inline tags: `<q>` (Learn's words), `<i>`
  (words from the question), `<b>`, `<code>`. `md()` in app.js neutralises every other tag.
- **Four parts, one job each.** Every question explains itself four ways: why each option is right or wrong, the answer,
  a concept walkthrough from zero, and an exam card. `docs/Teaching-model.md` says what each one is for, and
  `scripts/lesson.py` checks the walkthrough and the card.
- **Explanations never name an option by letter.** That's what makes "Shuffle answer options" safe. Keep it that way.
- **Case studies are a filter of their own.** The home screen lists the bank's `cases`, and you tick one, several or all.
  `F.cases` in app.js holds the ticked ones, and empty means off. With it on, a quiz keeps each case study's questions
  together (`byCase`). A new subject needs nothing extra: the panel shows whatever its bank has, and hides when it has none.
- **Quotes from Learn**: at most 14 words, at most one per source page per question. Tests enforce the length.
- **Bank `version`**: a whole number. Raise it with every change to a bank, and set `updated`. The updater compares file
  hashes, but it treats a bank with a higher local version as "newer than the release" and leaves it alone.
- **Release = manifest.** `scripts/make_manifest.py` lists every app and bank file with git's hash. `src/updater.py`
  compares with that list. Banks are stored `-text` in `.gitattributes`: a line-ending conversion would look like a change.
- **Preview until 1.00.** While `src/VERSION` starts with `0.`, questions marked `unverified` are allowed and the app labels
  them "Not checked yet". From 1.00 the tests reject them.
- **Never change** `org` / `name` in `pyproject.toml` (Android package id) or the name of `build.yml` (build numbers) or
  of the workflow in it (`Build`, which `macos.yml` waits for).

## Bank format

`{schema, code, title, cert, emoji, exam, links, domains, version, updated, sources, cases, questions, held}`.
A question: `id, number, type, source, stem, choices[{id, text, correct, exp, position, for}], prompts[{id, text, answer,
dump_alt}], correct_count, dump_alt, case, key_source, origin, topic_group, topic, verification, confidence, retired, also_orders,
original_answer, answer, walkthrough, exam_technique, sources`. `scripts/check_banks.py` is the exact contract.

- `type`: single-select, multi-select, yes-no, matching, ordering.
- `verification`: confirmed, dual-accepted (`dump_alt` = the source's key, also scores), corrected (`original_answer`),
  disputed, and in AB-400 learn-keyed and practice.
- `key_source`: portal (MS Level Up scored it), own (never confirmed), exam-bank.
- `cases`: `{id: {title, body}}`, the case studies. A question joins one through `case`. The app's Case studies filter and
  the master list's columns "Case study" and "Case study name" both read these two fields.
- `origin`: every source question merged into this one. `held`: questions kept out of quizzes, and why. Three of the
  four have a `work/out` file whose lesson predates the current shape (AI200-094, AZ700-269, AZ700-275). The checker
  skips them while they're held. Rewrite the lesson when one comes back.
- `walkthrough`, `exam_technique`: the concept walkthrough and the exam card. `scripts/lesson.py` is the contract for
  their shape, and every checker runs it.

## Which file is the source

Every question has an ID that never changes (`AZ104-251`), also inside the finished bank.

- **Eight subjects are built.** `scripts/grounding/merge.py` makes their banks from the files in `work/`. Change a file in
  `work/`, then merge. **Never edit those banks by hand**: the next merge undoes it. `merge.py --check` reports a bank
  that isn't what `work/` builds, and the tests run it.
- **AB-400 is edited in place.** It came over finished from the PL-400 app (`scripts/import_pl400.py`, run once) and has
  no files in `work/`. Its bank is the source.

| Where | What |
|---|---|
| `legacy/question-bank-sources/` | the original .md and .json files with their pictures |
| `work/raw/<CODE>.json` | those, merged and without repeats. Made by `scripts/import_banks.py work/raw` |
| `work/out/<ID>.md` | one finished, checked question each: verdict, explanations, sources. No file means not checked yet |
| `work/fixes.json` | typo fixes, questions to hold back, case studies to attach. Applied by `merge.py` |
| `work/reports/<batch>.md` | what each batch found odd |
| `Question_banks/` | the result the app reads. Made by `merge.py` |

## New questions: the Microsoft Learn check

Run these from the repository root (Python packages: `pip install scikit-learn pillow`):

1. `python scripts/grounding/progress.py`: what's left per subject.
2. `python scripts/grounding/make_batches.py`: writes the unchecked questions to `work/batches/*.md`, ten each.
   For one subject: `make_batches.py AZ-104 50` (50 is the first batch number).
3. For each batch, give a Claude agent this task: *Read `docs/BRIEF.md` in full, then the teaching contract and exemplar
   it names, then do batch NAME (`work/batches/NAME.md`) exactly as the brief says. Do the work yourself.*
   It writes `work/out/<ID>.md` files, so stopping halfway loses nothing.
4. Run the release checks below.

Every question gets the full explanation in one pass. The two-pass way (a concise check first, the lesson later) is
retired: `CHANGELOG.md` has its history.

**New source files.** Never put them in `Question_banks/`, the app's tests fail on files there. Put them in
`legacy/question-bank-sources/<CODE>/`, add the file to `JSON_BANK` in `scripts/import_banks.py`, list its repeats in
`MERGE` and its case-study questions in `CASE_OF`, and import to a temporary folder first: existing IDs must not move (new
questions go at the end). Then replace `work/raw`. While the new questions wait for their check, release with
`merge.py --checked-only`.

## Changing a question

1. A built subject: edit `work/out/<ID>.md`. Its format is in `docs/BRIEF.md`. A typo in a stem or an option goes in
   `work/fixes.json`. AB-400: edit `Question_banks/AB-400/AB-400.json`, raise `version` and set `updated`.
2. Every new or changed answer needs a Learn page that supports it. The rules are in `docs/BRIEF.md`, the voice in
   `docs/Teaching-model.md`.
3. Add a block to `work/reports/<subject>-fixes.md`: the part, the old words, the new words, the page that says so.
4. Run the release checks below, then push. Users see that subject under Updates.

A new subject is a new folder in `Question_banks/` plus an entry in `scripts/subjects.py`. The app finds it by itself.
An app change that breaks old banks (or the reverse) raises `SCHEMA` in `src/banks.py` and `schema` in the banks.

## Rewriting lessons in bulk: the refine pass

On 25 December 2026 the teaching model changed (`CHANGELOG.md` says why), and one pass rewrote the walkthrough and the
exam card of all 2,896 questions from each question's checked text. The tools stay for the next time the model changes.

1. `python scripts/grounding/refine.py status`: lessons in the current shape, per subject.
2. `python scripts/grounding/refine.py batches AZ-104 --all`: writes `work/batches/AZ104-r24.md` and so on, 20 questions
   each (15 for AB-400), with everything an author needs inside. Related questions sit together. Without `--all` it takes
   only lessons that aren't in the current shape.
3. For each batch, give a Claude agent this task: *Read `docs/REFINE.md` in full, then the teaching contract and exemplar
   it names, then do batch NAME (`work/batches/NAME.md`) exactly as the brief says. Do the work yourself.*
   It writes `work/refine/<ID>.md`: a walkthrough and a card, nothing else.
4. `python scripts/grounding/refine.py check`, then `python scripts/grounding/refine.py apply`. Apply refuses a file with
   errors, puts the rest into `work/out/` (AB-400: straight into its bank) and moves them to `work/refine/applied/`.
5. Run the release checks below.

The pass adds no facts: a rewrite may only use what the question's checked text already says, and the checker refuses a
number or a piece of code that isn't there (`--allow-new-facts` lets one through once you've confirmed it on Learn). It
also refuses a Yes/No lesson that lands on the wrong answer.

**What the 25 December pass cost.** One batch takes an Opus author about five minutes and 180,000 tokens, most of it
its own context read again at every step. 154 batches ran, up to 32 at once. They used up one 5-hour limit and, at the
very end, the week's Opus allowance. A batch that's cut off keeps the lessons it finished: delete the ones that fail the
checker, run `batches` again, and it picks up what's left.

**What the authors report.** They can't touch option explanations, answers or stems, so each batch writes what looked
wrong to `work/reports/<batch>.md`. After a pass, settle those notes against Learn (see "Changing a question") and give
the owner the judgment calls. For the 25 December pass that list is `work/reports/authors-notes.md`.

**Changing a lesson that already has the current shape.** The checker compares with the lesson as it is now. A fact you
bring back from an earlier version counts as new: confirm it in git history or on Learn, then use `--allow-new-facts`.

## Release checks

After any change to a question, from the repository root:

```
python scripts/grounding/check_item.py --all
python scripts/grounding/merge.py              (add --checked-only while new questions wait for their check)
python scripts/check_banks.py
python scripts/owner_review.py
python scripts/grounding/progress.py --write
python scripts/master_list.py                  (pip install openpyxl)
python -m pytest
```

`merge.py` raises the version of every bank that changed. `merge.py --only CODE` builds one subject.

## Working with several agents

- **Scratch files.** Tell each agent to keep scratch scripts in its own folder (`/tmp/<batch>/`). Two that shared one
  overwrote each other's files once.
- **Pace for the Learn check.** Claude's page reader allows about 800 reads an hour for everything running at once, reset
  on the hour. A batch of ten needs 20 to 25 reads, so start at most 30 batches an hour. `wait_for_hour.py` handles the
  waiting. Searches return titles only, so nearly every fact costs one read. A refine author reads a page only when
  the checked text looks wrong.
- **Cost of the Learn check.** One batch of ten takes an agent about 180,000 to 200,000 tokens and 6 minutes. Fourteen at
  once reached the owner's 5-hour usage limit. Files saved until then were complete, and the agents could be resumed.
