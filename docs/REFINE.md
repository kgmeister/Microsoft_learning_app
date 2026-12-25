# Refine brief: rewrite a batch of lessons

Run every command from the repository root. Read, in this order: this file, `docs/Teaching-model.md` (all of it; parts 4
and 5 are your job) and `docs/exemplar.md`.

More finished lessons, one per kind of question: `work/out/AZ104-001.md` (one answer), `work/out/AZ104-295.md` (Yes/No),
`work/out/AZ305-120.md` (matching), `work/out/AI200-155.md` (code to complete), `work/out/AB100-018.md` (case study),
`work/out/GH600-072.md` (disputed). Read the one that matches before you write that kind.

Every question in your batch already has checked explanations. You rewrite two of its four parts: the **concept
walkthrough** and the **exam card**. The option explanations, the answer detail and the sources stay as they are.

## Why

The reader is tired, on a phone and new to the subject. A lesson you rewrite already holds checked facts, so your job is
the teaching: the order, the words, and what gets left out. `docs/Teaching-model.md` says what a walkthrough and a card
look like. Where the current lesson misses that, bring it there.

The walkthrough keeps the substance and teaches it from zero. The card is a short list of things to do.

## Per question

1. Read the question in your batch file: the stem, the graded answer and the block "Checked text".
2. Write `work/refine/<ID>.md` with exactly two sections:

```
### walkthrough
#### Start here
...
### exam
> **...**
...
```

3. Run `python3 scripts/grounding/refine.py check <ID>`. Fix every ERR, and every WARN you agree with.

## Rules

- **The answer is fixed.** Your batch shows the graded answer, the verdict (confirmed, two answers accepted, disputed,
  corrected) and, where there is one, the source's key that also scores. Teach that answer. On a two-answer or disputed
  question, "Back to this question" says which answer Microsoft Learn supports and which one the source keys, the way the
  current text does. If you think the graded answer is wrong, write the lesson for it anyway and say so in your report.
- **No new facts.** Every fact, number, limit, default, date and name in your text comes from the question's "Checked
  text" block. That text was checked on Microsoft Learn. Your memory wasn't. The checker refuses a number or a piece of
  code that the checked text doesn't have. Write a small count as a word ("three steps").
- **Plain basics are the one exception.** "Start here" explains what a network, a container or a token is, at
  first-chapter level. If you aren't sure a statement holds for every version of the product, it isn't a basic: leave it
  out.
- **Keep the substance.** The current lesson's mechanisms, comparisons and extra details are your material, and most of
  them stay. A walkthrough runs 450 to 700 words. What goes: anything about the question before "Back to this question",
  talk about the page, rules and traps (they belong on the card), and jargon a beginner can't use.
- **Explain, don't just state.** Every step says what happens and why it matters. Every lookalike says what it's for and
  why it does or doesn't fit here. A list of bare facts teaches nobody.
- **A reason is a fact too.** Take the why from the checked text, or from plain logic the reader can follow ("the check
  fails until the record is visible"). Don't guess why Microsoft built something the way it did.
- **Size.** Aim for 500 to 620 words in the walkthrough. Go past 650 only when a matching or ordering question has many
  parts to cover. The card stays near 90 words.
- **Start from zero.** The reader hasn't met the vocabulary. "Start here" explains the two or three ideas the question
  takes for granted. Say each idea first, then give it its name. About six new terms a walkthrough.
- **Keep what works.** A clear sentence, a good everyday picture or a sharp one-liner in the current text can stay.
- **Quotes.** The walkthrough takes one `<q>` quote at most, and usually none: say the fact in your own words. A quote
  that already sits in the option explanations or the answer can't be used again. The card takes none.
- **Two-answer and disputed questions** need `**In the exam.**` on the card.
- **Yes/No series.** Questions in one series test one concept, so their walkthroughs may share text. Each "Back to this
  question" and each card fits its own solution.

## If the checked text looks wrong

Don't fix it from memory, and don't pass it on. Keep the doubtful fact out of your rewrite and list it in your report
with the question's ID. If you can search the web, check it on Microsoft Learn first (`allowed_domains:
["learn.microsoft.com"]`, plus `"docs.github.com"` for GH-300 and GH-600) and report what you found.

## Working rules

- Write files with the Write or Edit tool. A scratch note or script goes in `/tmp/<batch name>/` and nowhere else.
- Write nothing but `work/refine/<ID>.md` and your report. Never edit `work/out/`, the banks, the batch or the scripts.
- Save each question as soon as it's done, so a stop loses nothing.
- Do the work yourself. Don't start other agents and don't stop to ask.

## When you're done

Write `work/reports/<batch>.md` and reply with the same text, under 150 words: how many done, the checker's last line,
every fact you doubted and why (and what Learn said, if you looked), any graded answer or option explanation you think is
wrong, and any question whose stem or options look broken.
