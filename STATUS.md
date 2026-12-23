# Status

Checkpoint: **23 December 2026**, version **1.00**. How everything works is in `HANDOVER.md`.

## Where it stands

- **App**: built. Subject menu, quiz modes, review, updates for the app and for each subject.
- **Question banks**: six subjects, one JSON each, repeats removed, case studies and pictures attached.
- **Microsoft Learn check**: finished, including the second AI-200 bank (141 questions, `AI200-061` to `AI200-201`).
- **Full lessons** (walkthrough, comparison table, exam technique, like the PL-400 app): on every question of all six subjects.
- **Master list**: `Question Master List.xlsx`, every question by subject and topic. Made by `scripts/master_list.py`.

<!-- progress -->
| Subject | Questions | Checked | Full lessons | Both accepted | Disputed | Corrected |
|---|---|---|---|---|---|---|
| AB-100 | 170 | 170 | 170 | 4 | 3 | 0 |
| AI-103 | 223 | 223 | 223 | 1 | 2 | 0 |
| AI-200 | 200 | 200 | 200 | 2 | 5 | 1 |
| AZ-104 | 590 | 590 | 590 | 3 | 3 | 0 |
| AZ-305 | 340 | 340 | 340 | 9 | 9 | 0 |
| GH-600 | 58 | 58 | 58 | 0 | 0 | 0 |
| **Total** | **1581** | **1581** | **1581** | 19 | 22 | 1 |
<!-- /progress -->

"Both accepted" and "Disputed" answers are listed in `OWNER-REVIEW.md` with the reason. "Corrected" is AI-200
#120: the exam bank's answer can't work as printed, so you dropped it. No answer of your own turned out wrong.

## Next steps

1. Study. Every subject is complete.
2. Read `OWNER-REVIEW.md` and decide on anything you see differently.
3. If they turn up: the questions missing at the source (AB-100: 4, AI-103: 18, AI-200: 15).
4. Then: rename PL-400 to AB-400 and add it as version **1.10**.

## Waiting to be added

- **AZ-700**: `legacy/question-bank-sources/AZ-700/AZ-700.json`, 343 questions after removing 13 repeats (listed in the file under
  `removedRepeats`). `AZ-700-original.json` is the scrape as it came, 356 questions. Not checked on Learn, not in the app.
  - The same question with different answers, both kept: #92 and #107 (Windows activation behind a firewall), #18 and #220 (which
    resource needs subnet IP addresses), #133 and #335 (peering, old and new portal wording).
  - Near twins, both kept: #65 and #295 (ExpressRoute steps). Look alike but have different exhibits: #67 and #97, #371 and #384.
  - #198 asks for two answers and has one. #254 and #273 are lab simulations whose answer is a picture. #104, #133 and #161 lost
    the link to their case study.

- **GH-300**: `legacy/question-bank-sources/GH-300/GH-300.json`, 124 questions, no pictures or case studies. All of it was read for
  repeats and none were found, so the file is the scrape as it came. Not checked on Learn or GitHub Docs, not in the app.
  - Closest pair, both kept: #31 and #40 (blocking public code matches; #40 is about getting IP protection from Microsoft and GitHub).
  - Several answers describe older plans (Copilot Individual) and commands (`gh copilot suggest`): check for `retired`.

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

- 12 questions are kept out of quizzes: 1 in AI-200 (#94, exam bank #34, labels swapped at the source), 10 in AZ-104 (exam bank #84, 117, 188, 244, 250, 283, 358, 509, 568, 588) refer to
  a case study that isn't in the file, and 1 in GH-600 lost half its text.
- The second banks are incomplete at the source: AI-103 has 167 of 185 questions, AB-100 has 119 of 123, AI-200 has 141 of 156.
- Microsoft keeps changing Learn. Each question carries its sources, and "Things have moved on" marks what had already
  been retired or renamed in December 2026.
