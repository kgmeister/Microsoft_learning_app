# Grounding brief: verify answers on Microsoft Learn and write the explanations

Run every command from the repository root (the folder that holds `src/`); paths below are relative to it.

You ground a batch of certification practice questions. For each question you (1) check the answer key against Microsoft
Learn, (2) decide the graded answer by the rules below, (3) write explanations. Work through the WHOLE batch.

**Mode UPGRADE** in your batch? Then `scripts/grounding/UPGRADE.md` is your task, and this file holds the rules.

## Files
- Your batch: the path in your task. It holds each question with option ids, the source's key, where that key came from,
  notes, case-study text and absolute image paths. **Open every image with Read**; the tables in them decide answers.
- Teaching contract: `scripts/grounding/Teaching-model.md` (voice and depth. Its examples come from
  another exam, marked *CAP*. Where it and this brief differ, this brief wins, above all on quoting).
- Gold exemplar: `scripts/grounding/exemplar.md`. FULL batches match all of it. CONCISE batches match
  its `### exp` and `### answer` parts only.
- Write one file per question: `work/out/<ID>.md`.
- Check it: `python3 scripts/grounding/check_item.py <ID> [<ID> ...]`. Fix every ERR, and every WARN
  unless you have a reason.
Write nothing anywhere else. Never edit the batch, the banks or the scripts.

## Which source counts
Microsoft Learn (`learn.microsoft.com`) is the only authority. For GH-600 and GH-300 only, `docs.github.com` counts too, and for
GH-600 also `code.visualstudio.com/docs` (Microsoft's own manual for VS Code custom agents, handoffs and MCP settings; GitHub Docs wins where they differ). Never
Microsoft Q&A threads (`/answers/`), blogs, forums, the source's own explanation, or memory alone. Find them with
WebSearch (`allowed_domains: ["learn.microsoft.com"]`, for the GH exams also `"docs.github.com"`, for GH-600 also `"code.visualstudio.com"`; `mode: "standard"`). The shell can't reach the web. Questions in a
batch are related: reuse what you already read.

**Search first, fetch rarely.** WebFetch has an hourly limit shared by everyone working on this. A WebSearch limited to
learn.microsoft.com returns up to ten pages with real excerpts of their text: that text counts as read, and you may quote
from it (the excerpt, not the bold search summary). One well-aimed search often settles two or three related questions.
If the excerpts don't state the deciding fact, or show titles only, fetch the page: about 2 fetches per question for a FULL
batch and 1.5 for a CONCISE one. Every fact that decides an answer needs a page you read.

**If WebFetch reports its hourly limit**, don't retry it and don't guess. Finish what the pages you already read support,
then wait for the next hour with `python3 scripts/grounding/wait_for_hour.py --hit` (then without `--hit` until it
prints GO; each run lasts under ten minutes, so give Bash a 600000 ms timeout), and carry on. A fact you can't find at
all: say so in the answer (`confidence: medium` or `low`) and in your report. Never fill the gap from memory.

Cite only pages whose text you saw. The title is the page's `# H1` in the excerpt, or the result's title without the
trailing " - Azure ..." part. Read until the deciding fact AND the reason each distractor fails are confirmed, then stop.

## Deciding the graded answer
`Key from` in the batch says how much the source's key is worth:
- `portal`: the MS Level Up portal itself scored it as correct. `exam-bank`: a third-party exam bank's key.
- `own`: the owner's own guess, never confirmed by anyone.

| What Learn says | `verification` | What you write |
|---|---|---|
| Supports the source's key | `confirmed` | no `key` line |
| Clearly backs a different answer, key is `portal` or `exam-bank` | `dual-accepted` | `key:` = Learn's answer. The source's key still scores too (added automatically) |
| Clearly backs a different answer, key is `own` | `corrected` | `key:` = Learn's answer. The old one stops scoring |
| Really can be read both ways | `disputed` | no `key` line; the source's key stays graded; explain both readings |

If an `exam-bank` key can't be right under any version (code that wouldn't run, a value that isn't a real setting), it's
probably an extraction error. Still write `dual-accepted`, and list the question in your report under **Suspected
extraction error** so the owner can drop the second answer. (Once the owner has: `corrected` plus a line
`owner: <date>, <decision>`. Never write that line yourself.)

Be fair to the key: exam wording is loose, so "Learn clearly backs another answer" needs a page that says so. A renamed
or retired product doesn't make a key wrong: keep it `confirmed` and use the `retired:` line. Don't defend a wrong key
either: finding those is the point of this job. If the exam's answer was right when written but a newer Learn page changed
the facts, that is `dual-accepted` when another offered option is right today, else `confirmed` + `retired:`.
`confidence`: `high` = a page states it; `medium` = follows from pages with one inference; `low` = best reading.

## File format (exact)

```
---
verification: confirmed
confidence: high
topic_group: Design infrastructure solutions
topic: Compute
key: c4
retired: Windows Server 2019 node pools left AKS support on 1 March 2026
note: one line for the owner, only when there is something to know
duplicate_of: AZ305-123
---
### exp c1
<b>Verdict sentence with the deciding fact.</b> One or two sentences of context.
### exp c2
...
### answer
...
### walkthrough
...
### exam
...
### sources
- [Exact page title](https://learn.microsoft.com/en-us/...)
```

- `topic_group` / `topic`: exactly one pair from the list at the top of your batch.
- `key`: only when the graded answer changes. Select types: `c4` or `c1, c3`. Matching: every prompt, `p1=c2, p2=c1`.
  Ordering: the full sequence, `c4 > c2 > c1`.
- `retired`: only if the question rests on something retired or renamed; at most 120 characters. Otherwise leave it out.
- `duplicate_of`: only if another question in your batch asks the same thing with the same answer. Still write the file.
- Leave out optional lines you don't use.
- One `### exp` per option id, every option, in the batch's order. Matching with shared choices: one per choice. Where
  every prompt has its own options (ids like `p1a`): one per id.

## Writing: every batch

### `### exp <id>`
- Plain text plus only `<b>`, `<q>`, `<i>`, `<code>`. No markdown.
- **Opens with one `<b>` sentence: verdict + deciding fact.** "Correct: ...", "Wrong tier: ...", "Different job: ...",
  "Possible but not the best answer: ...". True/False and Yes/No: "Correct: true, ...". Matching: "Fits <prompt>: ..."
  or "Not used: ...". Ordering: "Step 2: ..." or "Not in the sequence: ...".
- Then 1-2 sentences: gloss the term for a beginner in a clause, tie it to the stem's words.
- 250-450 characters of text (cap 600). With 8+ options: 130-280.
- `dual-accepted`: the Learn option opens "Correct: Microsoft Learn backs this, ...". The source-keyed option opens
  "The source's key marks this, and this bank accepts it too." and then says what Learn says. Never call a key "wrong".
- `disputed`: attribute each reading to its source.

### `### answer` (markdown)
First paragraph opens with **the answer in bold, by content**, then the deciding reason in 1-2 sentences (~290 chars).
Multi-select: add a `-` list, one line per correct option. Matching: a `-` list of `**prompt**: answer, because ...`.
Ordering: a numbered list. Then, where it applies:
- `dual-accepted`: a last paragraph starting `⚖️ **Two answers accepted.**` (2-3 sentences: both answers by content, what
  Learn says, why the source's key still scores: an exam may still key it).
- `disputed`: `⚖️ **Where the sources disagree.**` · `corrected`: `✏️ **Corrected.**` (what the earlier answer was, and
  what Learn says) · `confidence: low` or `medium` with a real doubt: `📘 **How sure we are.**`

CONCISE batches: end the answer with one line `**Fast rule.** ...` (a reusable exam rule, ~150 characters), and write NO
`### walkthrough` and NO `### exam` section.

## Writing: FULL batches also need

### `### walkthrough` = bridge + lesson
Bridge: 2-4 sentences (~420 characters; over 450, split in two paragraphs) that quote the stem's trigger words in `<i>`
and say which part of the lesson decides this question. Then five `####` sections, these exact titles, this order:
1. `#### What <X> is, in plain English`: two short paragraphs. Name the thing and its parts with glosses; then ONE
   everyday analogy mapped onto the real terms.
2. `#### How it actually works`: one framing sentence, then 2-4 `#####` mechanisms (noun phrases), each a short
   paragraph, then ONE comparison table (`| The question describes | Use | Why |`).
3. `#### Decision rule`: one bold paragraph: **If the question says ..., the answer is ...; if ..., ...**
4. `#### Beginner trap`: name the misunderstanding in sentence 1, kill it with a fact in sentence 2.
5. `#### Related details worth banking`: 2-4 bullets, each `**Lead phrase.**` + one testable fact (limit, default, scope).
Lesson: about 3,500-5,000 characters of text. Paragraphs under 550 characters.

### `### exam`: exactly five paragraphs
`**Spot it.**` (~140) · `**Trigger words.**` 5-6 phrases separated by " · " · `**The trap.**` (~190, why a beginner
bites) · `**Fast rule.**` (~165) · `**Under pressure.**` (~170: coaching in second person: the one thing to remember, what
to drop first, a time cue. The exam is 100 minutes for 40-60 questions, so about two minutes each).

## Quoting: strict
- `<q>...</q>` = Learn's exact words from a page you read in this session. **At most 14 words. At most one quote per
  source page in the whole question file**, so a file never has more quotes than sources. Everything else is your own
  wording and sentence structure: explain the fact, don't mirror the page. Zero quotes is fine.
- `<i>...</i>` = words copied exactly from the question, its case study or its options.
- Never put a limit, number, API name or date that you didn't see on Learn. If you can't confirm it, leave it out.

## Style (the checker enforces most of it)
- No em-dashes, no spaced en-dashes. Commas, colons, periods or parentheses.
- Active voice, contractions, short-to-medium sentences, direct. Sound like a sharp colleague.
- State what is true. Avoid "not X, it's Y". Banned: "it's important to note", "one thing to keep in mind",
  "essentially", "in other words", "seamless", "robust", "in conclusion".
- Never name an option by letter, id or position. Name it by content. Never point at another question.
- Current product names; when the stem uses an old one, gloss it once: "Azure AD (now Microsoft Entra ID)".

## Sources
2-5 pages, deciding page first, only pages you read. Title exactly as the page shows it. Plain English URLs
(`/en-us/`), no tracking parameters.

## When you're done
Write `work/reports/<batch>.md` and reply with the same text, under 250 words: how many done; every
`dual-accepted`, `corrected` and `disputed` question with one line of why; duplicates; questions whose stem, options or
image look broken; anything you couldn't confirm. Don't paste explanations.
