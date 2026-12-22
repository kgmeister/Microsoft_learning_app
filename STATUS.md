# Status

Checkpoint: **23 December 2026**, version **0.90** (preview). How to continue is in `HANDOVER.md`.

## Where it stands

- **App**: built. Subject menu, quiz, exam mode, review, updates for the app and for each subject.
- **Question banks**: all six merged into one JSON per subject, repeats removed, case studies and pictures attached.
- **Microsoft Learn check**: unfinished. Unchecked questions are in the app with the source's own answer, marked
  "Not checked yet".

<!-- progress -->
| Subject | Questions | Checked | Left | Both accepted | Disputed | Corrected |
|---|---|---|---|---|---|---|
| AB-100 | 170 | 134 | 36 | 4 | 5 | 0 |
| AI-103 | 223 | 140 | 83 | 0 | 0 | 0 |
| AI-200 | 60 | 60 | 0 | 1 | 1 | 0 |
| AZ-104 | 590 | 375 | 215 | 2 | 2 | 0 |
| AZ-305 | 340 | 340 | 0 | 9 | 9 | 0 |
| GH-600 | 58 | 58 | 0 | 0 | 0 | 0 |
| **Total** | **1441** | **1107** | **334** | 16 | 17 | 0 |
<!-- /progress -->

"Both accepted" and "Disputed" answers are listed in `OWNER-REVIEW.md` with the reason. No answer of your own that you
hadn't confirmed turned out wrong ("Corrected" is 0).

## Next steps

1. Check the remaining AZ-104, AI-103 and AB-100 questions (steps in `HANDOVER.md`).
2. Re-read these, saved in the last minutes before the checkpoint. The answers rest on a Learn page, some of the
   wrong-option explanations don't: AI103-068, 101, 106, 179, 183, 187, 212, 214; AZ104-082, 122, 140, 210, 211, 417;
   AB100-065, 092, 101, 163.
3. Go through `OWNER-REVIEW.md` with the owner.
4. Run the final merge without `--partial`, set `src/VERSION` to `1.00`, push. That's version 1.00.
5. Only after 1.00 works on every device: rename PL-400 to AB-400 and add it as version **1.10**.

## Tested, and not tested yet

- Passed here: all automated tests (questions of every subject render and grade, sessions resume, updates, phone and
  desktop widths) and the portable Linux build.
- Only GitHub can build them, so not run yet: Windows portable, macOS portable, Android APK. Expect the first push to
  show whether they build.
- Not tried on a real phone or a real Windows PC yet.

## Setup on GitHub, once

- For the APK, add the repository secrets `ANDROID_KEYSTORE_BASE64` and `ANDROID_KEYSTORE_PASSWORD`, the same two as in
  Folder_and_media_processing. Without them the release has no APK.
- Every push to `main` builds a release. Users of a private repository need a token for updates (see `README.md`).

## Known gaps

- 11 questions are kept out of quizzes: 10 in AZ-104 (exam bank #84, 117, 188, 244, 250, 283, 358, 509, 568, 588) refer to
  a case study that isn't in the file, and 1 in GH-600 lost half its text.
- AZ-104 exam bank #388 and #587 also sound like case-study questions, but can be answered as they are.
- The second banks are incomplete at the source: AI-103 has 167 of 185 questions, AB-100 has 119 of 123.
