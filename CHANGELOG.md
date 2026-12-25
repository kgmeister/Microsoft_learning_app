# Change log

Newest first. How things work now is in `HANDOVER.md`.

### 2026-12-26: 2.01, case-study filter
- **App.** Every subject's home screen has a **Case studies** panel under Topic scope. It lists the subject's case studies
  with their question counts. Tick one, several or all of them ("All case studies"), and a quiz draws on those questions
  only. With none ticked the filter is off. It works together with the source, topic, type and answer-check filters, and
  the counts on the chips follow them.
- **Quiz order.** With the filter on, a quiz keeps each case study's questions together, so you read each scenario once.
  The case studies come in random order, and so do the questions inside each one (`byCase` in app.js). With the filter
  off, the order is as random as before.
- **It replaces** the tick box "Case-study questions only" under More filters, which was all or nothing. "Reset filters"
  there now resets types and answer checks. The panel has its own "Clear".
- **Master list.** Each subject sheet has two columns for the tag: **Case study** (Yes or No) and **Case study name**
  (ADatum Corporation, ZAVA, Contoso, Ltd. and so on). Before, one column held the name. The Overview counts the
  case-study questions per subject: 234 in 27 case studies. `master_list.py` now finds a column by its header, so a new
  column can't shift a formula.
- **Tests.** `test_case_study_filter` clicks through one, a few and all case studies in every subject and checks the pool
  and the quiz order. The width test also checks the home screen with every case study ticked. New
  `tests/test_master_list.py` compares the two columns with the banks and every formula with the header it counts. It
  needs openpyxl, which is now in `requirements-dev.txt`.
- No bank changed. The app files did (`src/web/app.js`, `app.css`), so the Updates screen offers an app update.
  `src/VERSION` is 2.01.

### 2026-12-25: 2.00, every lesson rewritten
- **What.** The refine pass ran on all 2,884 remaining lessons, so all 2,896 have the new walkthrough and exam card. 154
  batches, one author each, working only from the question's checked text. Walkthrough: median 604 words (nine in ten
  between 570 and 640). Card: median 98 words.
- **Unchanged by the rewrite.** Every answer, every verdict, every option explanation and every source: compared with
  1.10, only the walkthrough and the card differ. Two-answer and disputed questions keep both sides and an "In the exam"
  line.
- **Fixes the authors asked for.** 191 small fixes in 97 questions, each checked against its Learn page first: facts in
  option explanations and answers that Learn has since changed (retirement dates that passed, limits, a feature that now
  delegates), quotes cut to 14 words, and misprints in stems and options. The record is `work/reports/<subject>-fixes.md`.
  No answer changed. What needs the owner is in `work/reports/authors-notes.md`: 276 notes.
- **One verdict changed, on the owner's decision.** AZ-700 #119 is now disputed. The source keys static routes for an
  appliance in the hub. Learn says only routing intent can send traffic there, and routing intent would catch the network
  the question wants left out. The graded answer is the same. AB-400 #2 keeps its star in the notes: it's graded as
  confirmed, and Learn says one of its three steps isn't required.
- **`OWNER-REVIEW.md` shows the reason on long answers.** A matching or ordering answer used to fill the 600 characters
  before the paragraph that says where the sources disagree. `owner_review.py` now keeps that paragraph (20 entries).
- **The older lesson shape is gone.** `OLD_SHAPE_ALLOWED` and the older rules in `check_item.py` are removed, and a lesson
  in that shape is now an error. A question kept out of quizzes is exempt until it comes back.
- **`refine.py batches --all`** makes batches of every lesson, for the next change of the teaching model.
- **Checks.** No lesson was applied with a checker error. New checks: a Yes/No lesson has to land on the graded answer,
  and a single-answer card has to name the graded option. `check_item.py` now reads a question the way the merge builds
  it, so a lesson may quote a word that `work/fixes.json` repaired.
- **Authors' notes.** Each batch left a report in `work/reports/<batch>.md` (the `-r` files; twelve batches were cut off
  and have none).
- **Brief.** `docs/REFINE.md` gained three rules: the answer is fixed, a reason is a fact too, and a size target.

### 2026-12-25: New teaching model, walkthrough and exam card
- **Why.** Measured on all 2,896 lessons: a walkthrough ran to 630 words, about four phone screens. About nine in ten opened by
  pointing at the lesson's own layout ("the table below", "the second mechanism"). The exam section was five paragraphs,
  137 words: nine in ten opened by describing the question, six in ten ended on a time cue, and its fast rule restated the
  walkthrough's decision rule. One trigger phrase in eight wasn't in the question at all.
- **Now.** Four parts, one job each (`docs/Teaching-model.md`, rewritten for this project; the Alibaba Cloud examples are
  gone). The walkthrough teaches from zero in about 550 words: Start here (the basics), What it is, How it works (a reason
  with every step), Don't mix it up with, Back to this question, Also tested. The exam section is a card of about 90
  words: one line to remember, 2-4 `clue → **answer**` lines, First move, The trap, and In the exam on disputed and
  two-answer questions.
- **Owner's call, same day.** A first draft cut the walkthrough to 300 words. It was too terse to teach, and the card was
  right. So the walkthrough keeps the older lessons' substance: what changed is the order, the words and the duplication.
- **Pilot.** Twelve lessons have the new shape, at least one per subject and one per question type: AZ-104 #1 and #295,
  AZ-305 #73 and #120, AZ-700 #351, AI-103 #14, AI-200 #155, AB-100 #18, AB-400 #173 and #1376, GH-300 #14, GH-600 #72.
  Their walkthroughs went from a median of 635 words to 541, their cards from 140 to 95. Every fact was carried over from
  the checked text, and the facts of three were read on Learn again. Every bank moved up one version.
- **The other 2,884** keep the older shape until the refine pass reaches them (`HANDOVER.md`, "The refine pass"). The app
  shows both.
- `scripts/lesson.py` holds the rules for the new shape. `check_banks.py`, `check_item.py` and the new `refine.py` all use
  it, and `tests/test_lesson.py` covers it.
- `scripts/grounding/refine.py`: `status`, `batches`, `check`, `apply`. It works for every subject, AB-400 included.
- `merge.py --check` and a test: a bank of a built subject must be what `work/` builds. `HANDOVER.md` used to say "edit the
  bank" once the check was finished, and the next merge would have undone such an edit. Nobody had made one.
- One way to write a question: the full explanation in one pass. The concise mode and the upgrade brief are retired
  (`UPGRADE.md` became `REFINE.md`, `make_batches.py --upgrade` is gone, `check_item.py` no longer needs `--full`).
- Housekeeping: the teaching documents moved from `scripts/grounding/` to `docs/`. This log moved out of `HANDOVER.md`.
  `/work/refine/` is git-ignored.
- App: lists in lessons sit closer to the margin, and the card's first line is a callout. `src/web/app.css` only, so an
  older app shows the new lessons too, with a plainer callout.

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
