# Status

Checkpoint: **26 December 2026**, version **2.01**. How everything works is in `HANDOVER.md`, what changed is in `CHANGELOG.md`.

## Where it stands

- **App**: built. Subject menu, quiz modes, filters (source, topic, case study and more), review, updates for the app and
  for each subject.
- **Question banks**: nine subjects, one JSON each, repeats removed, case studies and pictures attached.
- **Microsoft Learn check**: finished, including the second GH-600 bank (88 questions, `GH600-059` to `GH600-146`).
- **Full lessons** (concept walkthrough and exam section): on every question of all nine subjects.
- **Lesson rewrite** (`docs/Teaching-model.md`, 25 December): done for all 2,896 lessons. Each has a walkthrough that
  teaches from zero (about 600 words) and an exam card (about 100). Every rewrite used only its question's checked text.
  No answer and no verdict changed, and two-answer and disputed questions still show both sides.
- **Fixes from the rewrite**: the authors flagged facts and misprints outside the lessons. 97 questions got small fixes,
  each checked against its Learn page (`work/reports/<subject>-fixes.md`). The notes for the owner are in
  `work/reports/authors-notes.md` (276). One led to a new verdict: you marked AZ-700 #119 as disputed on 25 December.
- **Master list**: `Question Master List.xlsx`, every question by subject and topic, tagged with its case study. Made by
  `scripts/master_list.py`.
- **Case studies**: 234 questions belong to one of 27 case studies, and every subject has at least one. The app filters
  on them (one, several or all), and the master list has the columns "Case study" and "Case study name".

<!-- progress -->
| Subject | Questions | Checked | Full lessons | Current shape | Both accepted | Disputed | Corrected |
|---|---|---|---|---|---|---|---|
| AB-100 | 170 | 170 | 170 | 170 | 4 | 3 | 0 |
| AI-103 | 223 | 223 | 223 | 223 | 1 | 2 | 0 |
| AI-200 | 200 | 200 | 200 | 200 | 2 | 5 | 1 |
| AZ-104 | 590 | 590 | 590 | 590 | 3 | 3 | 0 |
| AZ-305 | 340 | 340 | 340 | 340 | 9 | 9 | 0 |
| AZ-700 | 400 | 400 | 400 | 400 | 16 | 7 | 0 |
| GH-300 | 184 | 184 | 184 | 184 | 2 | 2 | 0 |
| GH-600 | 146 | 146 | 146 | 146 | 1 | 6 | 0 |
| AB-400 | 643 | 643 | 643 | 643 | 28 | 3 | 10 |
| **Total** | **2896** | **2896** | **2896** | **2896** | 66 | 40 | 11 |
<!-- /progress -->

"Both accepted" and "Disputed" answers are listed in `OWNER-REVIEW.md` with the reason. "Corrected" is ten
PL-400 practice questions built on a wrong exam answer, plus AI-200 #120: the exam bank's answer can't work as printed, so you dropped it. No answer of your own turned out wrong.

## Next steps

1. Read `work/reports/authors-notes.md`. One question keeps a star: AB-400 #2 is graded as confirmed, and Learn says
   one of its three steps (delegated permissions) isn't required. The lesson says so. It stays confirmed unless you say
   otherwise.
2. The same file lists 60 misprints that need the original question (cut-off code, exhibits, wrong names). Fix the ones
   you can check against your source.
3. Study. Every answer is checked, and every lesson teaches from zero.
4. Read `OWNER-REVIEW.md` and decide on anything you see differently.
5. If they turn up: the questions missing at the source (AB-100: 4, AI-103: 18, AI-200: 15, GH-600: 9).
6. AB-400 has no questions on what the new outline added: Power Apps code apps (two topics) and Microsoft Foundry agents, and only one on
   "Solution components". Write practice questions for them before anyone sits AB-400.

## About GH-600

- 58 MS Level Up questions (numbers unchanged) plus 88 from the exam bank. The two sets share no question: the first follows the course deck, the second is hands-on.
- One repeat: exam bank #50 and #65. #33/#48 (who deleted an artifact) and #92/#123 in the app (a stalled agent) look alike but ask different things.
- Two Contoso cases: `contoso` is the MS Level Up one, `contoso-ltd` (shown as "Contoso, Ltd.") comes from the exam bank. #13, #42, #57 and #61 have their case study back.
- Changed on import: exam bank #1, #23, #36 and #77 (see `SOURCE_NOTE` in the importer), and a doubled job in #51.
- Where the products moved on: the Copilot coding agent is now called Copilot cloud agent, its secrets have a type of their own, and VS Code is retiring the local agent
  setup that `handoffs` belong to. The questions say so under "Things have moved on".
- Weakest answer: #116. GitHub documents nothing like the hooks file it shows. The exam bank's answer is graded and the lesson teaches the real format.

## About AZ-700 and GH-300

- Kept apart on purpose (AZ-700, exam bank numbers): #92 and #107, #18 and #220, #133 and #335, #65 and #295, #67 and #97, #371 and #384.
- GH-300: the pairs that your notes call "same concept, separate questions" stay separate (05/13, 08/47, 11/59, 25/42, 32/40, 49/54, 55/56).
- Changed on import: AZ-700 exam bank #198 asked for two resources and offers one. #254 and #273 were lab simulations and are drop-down questions now.
  #104, #133, #161, #246, #258, #312 and #320 have their case study back.

## Tested, and not tested yet

- Passed here: all automated tests (questions of every subject render and grade, sessions resume, updates, phone and
  desktop widths) and the portable Linux build.
- Passed on GitHub (build 1, 23 December 2026): Windows, macOS, Linux and the signed Android APK all build.
- Passed against the real 0.90.1 release: updating the app, updating one subject, installing a missing subject.
- In use on the owner's own devices since 1.00.5.
- 25 December 2026, version 2.00, after the rewrite of every lesson: the bank, lesson, pipeline and updater tests pass in
  this folder (59 tests), `check_item.py --all` and `check_banks.py` report no errors, and `merge.py --check` rebuilds
  every bank byte for byte. All 93 tests, the browser ones included (every question renders and grades, phone and desktop
  widths, pictures load), pass on a copy with the same files. GitHub runs the whole set on the next push.
- 26 December 2026, version 2.01, the case-study filter: all 112 tests pass on a copy with the same files, the browser ones included
  (the filter clicked through in every subject, and the home screen at phone widths with every case study ticked). In
  this folder the 69 tests that need no browser pass, the new master-list ones included. GitHub runs the whole set on
  the next push.

## Setup on GitHub, once

- Every push to `main` builds a release. If the repository is private, in-app updates need a token (see `README.md`).

## Known gaps

- 14 questions are kept out of quizzes: 2 in AZ-700 (#269, #275, see `OWNER-REVIEW.md`), 1 in AI-200 (#94, exam bank #34, labels swapped at the source), 10 in AZ-104 (exam bank #84, 117, 188, 244, 250, 283, 358, 509, 568, 588) refer to
  a case study that isn't in the file, and 1 in GH-600 lost half its text.
- The second banks are incomplete at the source: AI-103 has 167 of 185 questions, AB-100 has 119 of 123, AI-200 has 141 of 156, GH-600 has 89 of 98 (missing: #82, 84, 87, 88, 90, 91, 93, 94, 97).
- Microsoft keeps changing Learn. Each question carries its sources, and "Things have moved on" marks what had already
  been retired or renamed in December 2026.
