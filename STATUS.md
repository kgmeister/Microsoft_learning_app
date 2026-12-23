# Status

Checkpoint: **23 December 2026**, version **1.00**. How everything works is in `HANDOVER.md`.

## Where it stands

- **App**: built. Subject menu, quiz modes, review, updates for the app and for each subject.
- **Question banks**: six subjects, one JSON each, repeats removed, case studies and pictures attached.
- **Microsoft Learn check**: finished, including the second AI-200 bank (141 questions, `AI200-061` to `AI200-201`).
- **Full lessons** (walkthrough, comparison table, exam technique, like the PL-400 app): AZ-305, AZ-104 and AI-103 have
  them. The others follow. Until then their questions show the concise explanation.

<!-- progress -->
| Subject | Questions | Checked | Full lessons | Both accepted | Disputed | Corrected |
|---|---|---|---|---|---|---|
| AB-100 | 170 | 170 | 30 | 4 | 4 | 0 |
| AI-103 | 223 | 223 | 223 | 1 | 2 | 0 |
| AI-200 | 201 | 201 | 10 | 3 | 6 | 0 |
| AZ-104 | 590 | 590 | 590 | 3 | 3 | 0 |
| AZ-305 | 340 | 340 | 340 | 9 | 9 | 0 |
| GH-600 | 58 | 58 | 0 | 0 | 0 | 0 |
| **Total** | **1582** | **1582** | **1193** | 20 | 24 | 0 |
<!-- /progress -->

"Both accepted" and "Disputed" answers are listed in `OWNER-REVIEW.md` with the reason. "Corrected" is 0: no answer of
your own that you hadn't confirmed turned out wrong.

## Next steps

Owner's order (23 December 2026): AB-100 first, then AI-103. Everything else is on the back burner.

1. Full lessons for AB-100: 30 of 170 done, 14 batches left (`AB100-b303` to `b316`; steps in `HANDOVER.md`, "From concise to full lessons").
2. AI-103 already has full lessons on all 223. What's open there: the 18 questions missing at the source.
3. Try the app on a real Windows PC and an Android phone.
4. Read `OWNER-REVIEW.md` and decide on anything you see differently. For AI-200, start with #94 (the exam bank's labels look
   swapped) and #120 (the exam bank's key can't work as printed).

Back burner:
- AI-200 stays concise, by the owner's choice. 10 of its questions have the full lesson.
- Full lessons for GH-600.
- After all that: rename PL-400 to AB-400 and add it as version **1.10**.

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
- The second banks are incomplete at the source: AI-103 has 167 of 185 questions, AB-100 has 119 of 123, AI-200 has 141 of 156.
- Microsoft keeps changing Learn. Each question carries its sources, and "Things have moved on" marks what had already
  been retired or renamed in December 2026.
