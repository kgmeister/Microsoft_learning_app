# Cert Quiz

Practice questions for Microsoft and GitHub certifications, checked against Microsoft Learn. One app, one folder per
subject, the same interface on a PC and on Android. It works offline.

| Subject | Exam | Explanations |
|---|---|---|
| AZ-305 | Designing Microsoft Azure Infrastructure Solutions | full lessons |
| AZ-104 | Microsoft Azure Administrator | full lessons |
| AI-200 | Developing AI Cloud Solutions on Azure | full lessons |
| AI-103 | Developing AI Apps and Agents on Azure | full lessons |
| AB-100 | Agentic AI Business Solutions Architect | full lessons |
| AB-400 | Extending Microsoft Power Platform Solutions with Code and AI (was PL-400) | full lessons |
| GH-600 | Developing in Agentic AI Systems | full lessons |
| AZ-700 | Designing and Implementing Microsoft Azure Networking Solutions | full lessons |
| GH-300 | GitHub Copilot | full lessons |

Pick a subject from the menu at the top left, on any screen. Each subject keeps its own quiz in progress, so you can
switch and come back.

## Get it on a PC (portable, nothing installed)

Download from the latest [release](https://github.com/kgmeister/Microsoft_learning_app/releases). To remove the app,
delete the folder.

- **Windows**: `CertQuiz-windows.zip`. Right-click it > **Properties** > tick **Unblock** > **OK**, then unzip it
  anywhere and double-click **Cert Quiz.cmd**. (Without Unblock, Smart App Control stops the extracted files.)
- **macOS** (Apple silicon): `CertQuiz-macos-arm64.tar.gz`. Unpack it, run `xattr -dr com.apple.quarantine CertQuiz`
  once in Terminal, then open **Cert Quiz.command**.
- **Linux** (x64): `CertQuiz-linux-x64.tar.gz`. Unpack it and run `./cert-quiz.sh`.
- **From a git clone, any system**: Python 3.10 or newer is all it needs. Run **Cert Quiz.cmd** or `./cert-quiz.sh`, or
  `python src/app.py`.

It opens in its own window through Edge, Chrome or another Chromium browser, or as a tab in your default browser if there
is none (`--browser` always does that). Closing the window ends the app.

## Get it on Android

Open the latest release on the phone, download `CertQuiz.apk`, open it and tap **Install**. The first time, Android asks
you to allow installs from your browser.

## Updates

**Updates** in the app checks GitHub and lists what is newer. Tick what you want:

- **Cert Quiz**: the app itself. On a PC it downloads the changed files and restarts. On Android it opens the new APK.
- **Any subject**: only that question bank. Subjects you don't have yet are listed as "Not installed" and are never
  ticked for you.

Every downloaded file is checked against GitHub's hash before anything is replaced. Replaced files go to
`data/update_backup/`. In a git clone, one `git pull` updates everything together. From the command line:
`python src/app.py --update` (everything) or `--update AZ-305 AZ-104` (only those).

The app goes online only from that screen and when you click a link. If the repository is private, put a read-only token
in `data/update_config.json`: `{"github_token": "github_pat_..."}`. That file is git-ignored; never commit it.

## How answers are checked

Microsoft Learn is the authority (for GH-600 and GH-300 also GitHub Docs). After you submit, a badge shows how each answer stands:

| Badge | Meaning |
|---|---|
| Verified on Learn | Learn supports the source's answer |
| Two answers accepted | Learn backs one answer, the exam source keyed another. Learn's is graded; the source's scores too, because an exam may still use it |
| Answered from Learn | AB-400 only: the exam bank printed no answer, so it comes straight from Learn |
| Practice question | AB-400 only: written for the app from Learn |
| Answer corrected | An answer nobody had confirmed didn't match Learn, so it was replaced |
| Answer disputed | Learn can be read both ways; the source's answer is graded and both readings are explained |

`OWNER-REVIEW.md` lists every question that is corrected, disputed or has two answers, plus the ones kept out of quizzes and why.

"Things have moved on" marks questions about something retired or renamed since they were written.

## Files

```
Question_banks/<CODE>/   <CODE>.json (questions, answers, explanations) and assets/ (images): the source of truth
src/                     the app: a small Python server (standard library only) and the page in src/web/
scripts/                 portable build, release manifest, bank checks, and how the banks were imported and grounded
OWNER-REVIEW.md          answers where Learn and the source disagree, and questions kept out of quizzes
legacy/                  the original question files the banks were made from
tests/                   python -m pytest (pip install -r requirements-dev.txt; playwright install chromium)
```

Every push to `main` runs `.github/workflows/build.yml`: tests, the portable apps, the APK, and a release named
`<src/VERSION>.<run number>`. `macos.yml` then adds the macOS app, which can take 15 minutes longer. The APK is signed with the key in two repository secrets.
Without them the Android job fails and the release has no APK; the PC versions still build.

### Signing key for the APK (once)

In Git Bash, in a folder outside this repository. It asks for a new password twice:

```
export MSYS_NO_PATHCONV=1
openssl req -x509 -newkey rsa:2048 -nodes -days 10950 -keyout key.pem -out cert.pem -subj "/CN=Cert Quiz"
openssl pkcs12 -export -inkey key.pem -in cert.pem -name upload -out cert-quiz-key.p12
base64 -w0 cert-quiz-key.p12 > cert-quiz-key.txt
rm key.pem cert.pem
```

On GitHub, **Settings > Secrets and variables > Actions**: `ANDROID_KEYSTORE_BASE64` = the content of `cert-quiz-key.txt`,
`ANDROID_KEYSTORE_PASSWORD` = the password. Back up `cert-quiz-key.p12` and the password: an APK signed with another key
can't be installed over the old one.
