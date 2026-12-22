# Upgrade brief: from concise to the full lesson

Run every command from the repository root. Read, in this order: this file, `scripts/grounding/BRIEF.md` (its rules for
FULL batches, quoting, style and sources all apply), `scripts/grounding/Teaching-model.md`, `scripts/grounding/exemplar.md`.

Each question in your batch already has a finished, checked file: `work/out/<ID>.md`, with the option explanations, the
answer and sources. Your job is to turn it into a FULL one, in place. Work through the whole batch.

## Per question
1. Read the question in the batch (open every image with Read) and its current `work/out/<ID>.md`.
2. Fetch the pages it already cites, plus what the lesson needs. **Every fact in the lesson comes from a page you read in
   this session**: a limit, default, scope, step, price rule or date you can't confirm stays out. Questions in a batch are
   related, so one page often serves several. Budget: about 2 fetches per question, 22 for a batch of ten.
3. Write the `### walkthrough` (bridge + the five sections, one table) and the `### exam` section (five paragraphs).
4. Move the answer's `**Fast rule.**` line into the exam section and improve it. Remove it from `### answer`.
5. Improve what's there: keep an option explanation that is already good. Rewrite it when it's vague, when it doesn't
   gloss a term a beginner wouldn't know, or when it says what an option isn't without saying what it's really for.
   Explanations under about 230 characters usually need more (matching and long option lists can stay shorter).
6. Check the verdict again with what you read. If Learn contradicts the graded answer, or settles a `disputed` or
   `medium` one, change it by BRIEF.md's table and say so in your report.
7. Sources: 2-5, deciding page first, only pages you read in this session.

## What makes the lesson good
- It teaches the concept so the reader could answer three *other* questions about it. It isn't the answer retold.
- The table's rows are the situations exam questions describe, with the confusable services or settings side by side.
  Include the option the question offers and the reader would mix up.
- One analogy, everyday and mapped onto the real terms. Vary it: no restaurant, hotel or library in more than one
  question of your batch.
- Two questions on the same topic get different lessons: each centers on what decides *its* question.
- Portal, CLI and PowerShell questions: teach what the command or blade does and how to recognize the right one.
- Yes/No series ("Does this meet the goal?"): name the solution that would work. Questions in one series test one concept,
  so they may share much of the lesson text, as long as each bridge, trap and exam section fits its own solution.
- Calculation questions (backup counts, availability sets, subnets): show the arithmetic step by step in a mechanism.

## Working rules
- Write files with the Write or Edit tool. Any scratch script or note goes in `/tmp/<batch name>/` and nowhere else.
- Save each question as soon as it's done, so a stop loses nothing.
- When a file is finished: `python3 scripts/grounding/check_item.py --full <ID>`. Fix every ERR, and every WARN you agree with.
- If WebFetch reports its hourly limit, follow BRIEF.md: `wait_for_hour.py --hit`, then without `--hit` until GO.
- Do the work yourself. Don't start other agents and don't stop to ask.

## When you're done
Write `work/reports/<batch>.md` and reply with the same text, under 150 words: how many done, every verdict or
confidence you changed and why, any mistake you found in the old text, anything still unbacked.
