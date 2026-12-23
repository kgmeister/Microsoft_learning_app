# Status

Checkpoint: **24 December 2026**, version **1.10**. How everything works is in `HANDOVER.md`.

## Where it stands

- **App**: built. Subject menu, quiz modes, review, updates for the app and for each subject.
- **Question banks**: nine subjects, one JSON each, repeats removed, case studies and pictures attached.
- **Microsoft Learn check**: finished, including the second AI-200 bank (141 questions, `AI200-061` to `AI200-201`).
- **Full lessons** (walkthrough, comparison table, exam technique, like the PL-400 app): on every question of all nine subjects.
- **Master list**: `Question Master List.xlsx`, every question by subject and topic. Made by `scripts/master_list.py`.

<!-- progress -->
| Subject | Questions | Checked | Full lessons | Both accepted | Disputed | Corrected |
|---|---|---|---|---|---|---|
| AB-100 | 170 | 170 | 170 | 4 | 3 | 0 |
| AI-103 | 223 | 223 | 223 | 1 | 2 | 0 |
| AI-200 | 200 | 200 | 200 | 2 | 5 | 1 |
| AZ-104 | 590 | 590 | 590 | 3 | 3 | 0 |
| AZ-305 | 340 | 340 | 340 | 9 | 9 | 0 |
| AZ-700 | 400 | 400 | 400 | 16 | 6 | 0 |
| GH-300 | 184 | 184 | 184 | 2 | 2 | 0 |
| GH-600 | 58 | 58 | 58 | 0 | 0 | 0 |
| AB-400 | 643 | 643 | 643 | 28 | 3 | 10 |
| **Total** | **2808** | **2808** | **2808** | 65 | 33 | 11 |
<!-- /progress -->

"Both accepted" and "Disputed" answers are listed in `OWNER-REVIEW.md` with the reason. "Corrected" is ten
PL-400 practice questions built on a wrong exam answer, plus AI-200 #120: the exam bank's answer can't work as printed, so you dropped it. No answer of your own turned out wrong.

## Next steps

1. Study. Every subject is complete.
2. Read `OWNER-REVIEW.md` and decide on anything you see differently.
3. If they turn up: the questions missing at the source (AB-100: 4, AI-103: 18, AI-200: 15).
4. AB-400 has no questions on what the new outline added: Power Apps code apps (two topics) and Microsoft Foundry agents, and only one on
   "Solution components". Write practice questions for them before anyone sits AB-400.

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

## Setup on GitHub, once

- For the APK, add the repository secrets `ANDROID_KEYSTORE_BASE64` and `ANDROID_KEYSTORE_PASSWORD` (how: `README.md`,
  "Signing key for the APK"). Without them the Android job fails and the release has no APK; the PC versions still build.
- Every push to `main` builds a release. If the repository is private, in-app updates need a token (see `README.md`).

## Known gaps

- 14 questions are kept out of quizzes: 2 in AZ-700 (#269, #275, see `OWNER-REVIEW.md`), 1 in AI-200 (#94, exam bank #34, labels swapped at the source), 10 in AZ-104 (exam bank #84, 117, 188, 244, 250, 283, 358, 509, 568, 588) refer to
  a case study that isn't in the file, and 1 in GH-600 lost half its text.
- The second banks are incomplete at the source: AI-103 has 167 of 185 questions, AB-100 has 119 of 123, AI-200 has 141 of 156.
- Microsoft keeps changing Learn. Each question carries its sources, and "Things have moved on" marks what had already
  been retired or renamed in December 2026.
