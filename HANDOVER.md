# Handover

Read this first, then `STATUS.md` (how far things are, what's next) and `README.md` (for users). Keep all three current:
add a dated entry at the top of **Change log** with every change.

## What this is

Cert Quiz: one quiz app for several certifications. Interface and quiz behaviour come from the PL-400 quiz app
(`SG_GECO-AI_PL-400-quizapp`), packaging and update logic from `Folder_and_media_processing`.

## Design decisions

- **One interface, one backend.** The page (`src/web/`) is plain HTML/CSS/JS. `src/server.py` serves it on 127.0.0.1 with
  Python's standard library only. A PC shows it in a Chromium app window; the APK runs the same server inside Flet and
  shows it in a web view (Flet's WebView doesn't exist on Windows or Linux, which is why the PC doesn't use Flet).
- **No packages on a PC.** Portable builds carry a bare Python. Don't add a dependency without a strong reason.
- **State lives in `data/state.json`**, not in the browser, so it travels with the portable folder.
- **A bank is one JSON file** plus `assets/`. Text fields are markdown with four inline tags: `<q>` (Learn's words), `<i>`
  (words from the question), `<b>`, `<code>`. `md()` in app.js neutralises every other tag.
- **Explanations never name an option by letter.** That's what makes "Shuffle answer options" safe. Keep it that way.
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
- `origin`: every source question merged into this one. `held`: questions kept out of quizzes, and why.

## Continuing the Microsoft Learn check

Every question has an ID that never changes (`AZ104-251`), also inside the finished bank.

| Where | What |
|---|---|
| `legacy/question-bank-sources/` | the original .md and .json files with their pictures |
| `work/raw/<CODE>.json` | those, merged and without repeats. Made by `scripts/import_banks.py work/raw` |
| `work/out/<ID>.md` | one finished, checked question each. No file means not checked yet |
| `work/reports/<batch>.md` | what each checking batch found odd |
| `work/fixes.json` | typo fixes, questions to hold back, case studies to attach. Applied by `merge.py` |
| `Question_banks/` | the result the app reads. Made by `merge.py`, never edited while the check is unfinished |

Run these from the repository root (Python packages: `pip install scikit-learn pillow`):

1. `python scripts/grounding/progress.py`: what's left per subject.
2. `python scripts/grounding/make_batches.py`: writes the unchecked questions to `work/batches/*.md`, about 20 each.
   For one subject: `make_batches.py AZ-104 50` (50 is the first batch number).
3. For each batch, give a Claude agent this task: *Read `scripts/grounding/BRIEF.md` in full, then the teaching contract
   and exemplar it names, then do batch NAME (`work/batches/NAME.md`) exactly as the brief says. Do the work yourself.*
   It writes `work/out/<ID>.md` files, so stopping halfway loses nothing.
4. `python scripts/grounding/check_item.py --all`, then `python scripts/grounding/merge.py` (add `--partial` while some
   questions are unchecked). It raises the version of every bank that changed. Then `python scripts/check_banks.py`,
   `python scripts/owner_review.py`, `python scripts/grounding/progress.py --write`, `python scripts/master_list.py` and
   `python -m pytest`.

**From concise to full lessons.** `make_batches.py AZ-104 100 --upgrade` writes batches of ten checked questions that
don't have the full lesson yet. The agent's task is `scripts/grounding/UPGRADE.md`. Finish with the same step 4.

**Several agents at once.** Tell each to keep scratch scripts in its own folder (`/tmp/<batch>/`). Two that shared one
overwrote each other's files once.

**Pace.** Claude's page reader allows about 800 reads an hour for everything running at once, reset on the hour. A batch of
20 needs 30 to 40 reads, so start at most 20 batches an hour. `wait_for_hour.py` handles the waiting. Searches return
titles only, so nearly every fact costs one read.

**New source files.** Never put them in `Question_banks/`, the app's tests fail on files there. Put them in `legacy/question-bank-sources/<CODE>/`, add the file to `JSON_BANK` in
`scripts/import_banks.py`, list its repeats in `MERGE` and its case-study questions in `CASE_OF`, and import to a temporary
folder first: existing IDs must not move (new questions go at the end). Then replace `work/raw`.

## Adding or changing questions (once the check is finished)

1. Edit `Question_banks/<CODE>/<CODE>.json`. Every new or changed answer needs a Learn page that supports it. The rules
   are in `scripts/grounding/BRIEF.md`, the voice in `Teaching-model.md` and `exemplar.md` next to it.
2. Raise `version`, set `updated`, run `python scripts/check_banks.py`, `python scripts/owner_review.py`, then
   `python -m pytest`.
3. Push. Users then see that subject under Updates.

A new subject is a new folder in `Question_banks/` plus an entry in `scripts/subjects.py`. The app finds it by itself.
An app change that breaks old banks (or the reverse) raises `SCHEMA` in `src/banks.py` and `schema` in the banks.

## Change log

### 2026-12-24: Second GH-600 bank
- `GH-600-partial.json` (89 questions, 13 pictures) gave 88 new questions, `GH600-059` to `GH600-146`. The first 58 didn't move. Bank #50 and #65 are one question.
- All 88 are checked and have the full lesson (`GH600-b400` to `b408`): 81 confirmed, 6 disputed (#71, #72, #100, #104, #112, #115), 1 with two accepted answers (#79).
- GH-600 may also cite `code.visualstudio.com/docs`: custom agents, handoffs and MCP settings of VS Code are documented there and nowhere on Learn.
  `BRIEF.md`, `check_item.py` and `check_banks.py` know it. No other subject may.
- New in the importer: `NO_PICTURE` (pictures the text already covers) and `TEMPLATE` (repairs to a code sample; it stops if the text isn't found). Empty
  drag-and-drop labels become "Blank 1", "Blank 2". The other seven subjects come out byte for byte the same.
- GH-600 is a full-lesson subject in `make_batches.py` and `check_item.py` from now on.
- #111 is an ordering question where swapping the first two steps also works. It's graded in the exam bank's order, and the lesson says so.

### 2026-12-24: 1.10, PL-400 joins as AB-400
- Microsoft replaced exam PL-400 by AB-400 on 16 October 2026. All 643 questions of the PL-400 app (its v3.2.0) are here as subject AB-400, with answers and
  lessons unchanged and the same question numbers. `scripts/import_pl400.py` made the bank once; from now on edit `AB-400.json`. It has no files in `work/`.
- Every question got a topic from the AB-400 outline (`GROUP` and `MOVE` in the importer). 101 questions on topics Microsoft dropped (canvas apps, Power Pages,
  Power BI, chatbots, app troubleshooting) sit under "PL-400 only: no longer in the outline", so a click leaves them out.
- Two new values of `verification`: `learn-keyed` (the source printed no answer) and `practice` (written for the app). The PL-400 app's AI-corrected ones are `corrected`.
- The 14-word quote limit doesn't apply to AB-400: its lessons quote Learn at more length. Keep to the limit in anything new.
- `check_banks.py` accepts pictures in answers and lessons too. `shrink()` moved to `scripts/shrink.py`.

### 2026-12-24: AZ-700 complete
- 400 questions checked on Microsoft Learn, all with the full lesson (`AZ700-b100` to `b139`), 193 pictures. AZ-700 bank version 1.
- Two are held back: #275 (its exhibit is missing at the source) and #269 (none of its options does what it asks).
- Exam bank #246, #258, #312 and #320 have their case study back, and #5 shows its whole script.
- `also_orders` on #91: the source itself says several orders are correct.
- DDoS questions sit under "Network monitoring", where the study guide has them.
- App: long names without spaces (cmdlets, URLs) wrap on a phone. The width and picture tests now cover the new subjects.

### 2026-12-24: GH-300 complete
- All 184 questions are checked on GitHub Docs and Microsoft Learn and have the full lesson (`GH300-b200` to `b217`): 180 confirmed, 2 with two
  accepted answers (#69, #93), 2 disputed (#79, #168). GH-300 bank version 1.
- `merge.py --only CODE` releases one subject while another is still being checked.
- Import fix: matching answers compare the exact text first. "Copilot Pro" and "Copilot Pro+" had been mixed up (GH-300 #53), and a choice that the
  portal lists twice (AZ-700 #48) is kept once.
- The browser test ignores code when it looks for stray markup: `/scripts/**` is a path.

### 2026-12-23: AZ-700 and GH-300 merged and imported
- Sources are in `legacy/question-bank-sources/`, with the MS Level Up sets next to the exam banks. `import_banks.py` merges them; the six older
  subjects come out byte for byte the same.
- `bank_sources.py` now reads answer lines like "- Option 2: its text" and stops if the number and the text disagree. Before, it read
  49 of the 60 AZ-700 answers as "no answer".
- Both MS Level Up sets count as `portal` keys, because every answer was confirmed after the set. If Learn disagrees, both answers score.
- GH-300 may cite GitHub Docs, like GH-600. `SOURCE_NOTE`, `BULLETS` and the new `STEM` entries in the importer list every change to a source's text.

### 2026-12-23: Two owner decisions in AI-200
- #120: the exam bank's answer can't work as printed, so it no longer scores (`corrected`, with an `owner:` line in the file).
- #94 (exam bank #34) is held back: its labels are swapped at the source. The number stays unused. A saved AI-200 quiz that
  contains it can't be resumed. 1,581 questions are left in the app.

### 2026-12-23: Full lessons for AI-200 and GH-600: every subject is complete
- AI-200 batches `b500` to `b518`, GH-600 batches `b300` to `b305`. No graded answer or verdict changed. Corrections to the old
  texts are in `work/reports/`.
- Where Learn contradicts itself, the lessons say so: changing a vector policy after creation (new container, or drop and add
  back) and whether `/home` storage is on by default for Linux custom containers.

### 2026-12-23: Updates screen says why there's nothing to tick
- A release that only changes question banks has a higher number but the same app, so the app keeps its own version number.
  The screen now says so (`app_same` in `updater.check()`), and rows without an update show a faded tick box and a note.

### 2026-12-23: Releases no longer wait for macOS
- `build.yml` builds Windows, Linux and Android and publishes. `macos.yml` runs after it and adds the macOS file. Before, a
  release and the next push waited up to 15 minutes for a free Mac at GitHub. If none comes free, only "macOS app" turns red.
- `/Claude outputs/` is git-ignored: copies of files sent in a chat landed there and got committed.

### 2026-12-23: AB-100 full lessons, master list
- All 170 AB-100 questions have the full lesson: batches `AB100-b300` to `b316`. #141 went from disputed to confirmed: Learn's
  ROI forecasting guide starts with the cost steps. #122 went from disputed to confirmed: Learn says Copilot search in Power BI ranks endorsed
  items higher. Small corrections in the old texts are listed in `work/reports/AB100-b30*.md`. AB-100 bank version 4.
- Cost, for planning: one batch of ten full lessons takes an agent about 180,000 to 200,000 tokens and 6 minutes. Fourteen at once
  reached the owner's 5-hour usage limit. Files saved until then were complete, and the agents could be resumed.
- `scripts/master_list.py` writes `Question Master List.xlsx`. Run it after every `merge.py`.

### 2026-12-23: Second AI-200 bank checked and released
- All 141 questions are checked on Learn: 134 confirmed, 2 with two accepted answers (#67, #120), 5 disputed (#86, #94, #99,
  #180, #200). They have concise explanations. AI-200 bank version 3.
- `also_orders` on an ordering question: other sequences the source itself calls correct. They score like the key. Set in
  `work/fixes.json`, first used on #100.
- The browser test fails on the word "undefined" in an explanation, even in a sensible sentence. Word it differently.

### 2026-12-23: Second AI-200 bank imported, first AI-200 full lessons
- `AI-200-partial.json` gave 141 new questions, none of them a repeat. IDs 001 to 060 didn't move. They went
  into `work/raw` first and stayed out of the app until they were checked.
- `merge.py --checked-only` leaves unchecked questions out of the banks. Use it while a new batch is in progress: from 1.00
  the tests reject unchecked questions, and every push to `main` is a release.
- The scrape attached the answer area of bank #128 to the whole Proseware case study. The importer removes it.
- Ten AI-200 questions have the full lesson (`work/reports/AI200-b300.md`). AI-200 bank version 2.

### 2026-12-23: Full lessons for AZ-104 and AI-103
- Every AZ-104 and AI-103 question has the full PL-400 style lesson (walkthrough, table, beginner trap, exam technique).
  AB-100, AI-200 and GH-600 follow the same way (`UPGRADE.md`).
- Re-reading Learn also corrected small inaccuracies in the concise texts; `work/reports/AZ104-b1*.md` and
  `AI103-b2*.md` list them. Verdicts changed: AZ-104 #162 is now disputed, #153 confirmed.

### 2026-12-23: Home button
- **Home** on every screen goes to the list of subjects. The subject keeps its place, and its card says "Quiz in progress".
  Android's back button goes quiz > subject > Home > out.

### 2026-12-23: 1.00
- Every question is checked against Microsoft Learn (1,441 of 1,441).
- Four AZ-104 questions (exam bank #430, 432, 433, 434) sat under the wrong scenario in the source file. The right one is
  rebuilt from their own explanations: `GUESTS` in `scripts/import_banks.py`.
- Seven code questions now show the whole sample instead of one line (`SHOW_CODE`), and two garbled prompt pairs are fixed.
- Release step: "Re-run all jobs" now updates the existing release. Before, it failed because the number was taken.

### 2026-12-23: 0.90, first checkpoint
- Built the app: one page and one server for PC and Android, subject menu, updater for the app and each subject, portable
  builds and APK through GitHub Actions.
- Merged 1,839 source questions into 1,441 (13 of the removed ones are repeats inside the second AI-103 and AB-100 files), plus 11 held back.
- Put the case studies back on questions that had lost them (AZ-305, AZ-104, AI-103, AB-100).
- Import fix: options that differ only in symbols are now kept apart (AI-103 bank #103, AB-100 bank #57 had a wrong key).
