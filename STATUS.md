# Status

Checkpoint: **23 December 2026**, version **1.00**. How everything works is in `HANDOVER.md`.

## Where it stands

- **App**: built. Subject menu, quiz modes, review, updates for the app and for each subject.
- **Question banks**: six subjects, one JSON each, repeats removed, case studies and pictures attached.
- **Microsoft Learn check**: finished.
- **Full lessons** (walkthrough, comparison table, exam technique, like the PL-400 app): AZ-305 has them. The other subjects
  get them one by one, AZ-104 first. Until then a question shows its concise explanation.

<!-- progress -->
| Subject | Questions | Checked | Full lessons | Both accepted | Disputed | Corrected |
|---|---|---|---|---|---|---|
| AB-100 | 170 | 170 | 0 | 4 | 5 | 0 |
| AI-103 | 223 | 223 | 0 | 1 | 2 | 0 |
| AI-200 | 60 | 60 | 0 | 1 | 1 | 0 |
| AZ-104 | 590 | 590 | 0 | 3 | 3 | 0 |
| AZ-305 | 340 | 340 | 340 | 9 | 9 | 0 |
| GH-600 | 58 | 58 | 0 | 0 | 0 | 0 |
| **Total** | **1441** | **1441** | **340** | 18 | 20 | 0 |
<!-- /progress -->

"Both accepted" and "Disputed" answers are listed in `OWNER-REVIEW.md` with the reason. "Corrected" is 0: no answer of
your own that you hadn't confirmed turned out wrong.

## Next steps

1. Full lessons for AZ-104, then AI-103, AB-100, AI-200 and GH-600 (steps in `HANDOVER.md`, "From concise to full
   lessons"). The table above shows how far each one is.
2. Try the app on a real Windows PC and an Android phone.
3. Read `OWNER-REVIEW.md` and decide on anything you see differently.
4. Only after all that: rename PL-400 to AB-400 and add it as version **1.10**.

## Tested, and not tested yet

- Passed here: all automated tests (questions of every subject render and grade, sessions resume, updates, phone and
  desktop widths) and the portable Linux build.
- Passed on GitHub (build 1, 23 December 2026): Windows, macOS, Linux and the signed Android APK all build.
- Passed against the real 0.90.1 release: updating the app, updating one subject, installing a missing subject.
- Not tried on a real phone or a real Windows PC yet.

## Setup on GitHub, once

- For the APK, add the repository secrets `ANDROID_KEYSTORE_BASE64` and `ANDROID_KEYSTORE_PASSWORD` (how: `README.md`,
  "Signing key for the APK"). Without them the Android job fails and the release has no APK; the PC versions still build.
- Every push to `main` builds a release. If the repository is private, in-app updates need a token (see `README.md`).

## Known gaps

- 11 questions are kept out of quizzes: 10 in AZ-104 (exam bank #84, 117, 188, 244, 250, 283, 358, 509, 568, 588) refer to
  a case study that isn't in the file, and 1 in GH-600 lost half its text.
- The second banks are incomplete at the source: AI-103 has 167 of 185 questions, AB-100 has 119 of 123.
- Microsoft keeps changing Learn. Each question carries its sources, and "Things have moved on" marks what had already
  been retired or renamed in December 2026.
