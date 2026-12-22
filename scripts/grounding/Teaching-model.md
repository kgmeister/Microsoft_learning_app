# Teaching model — how every explanation teaches

This is the calibration document for anyone (any person, any model) who writes or revises
explanations, answers, bridges, exam technique or concept walkthroughs for an exam-preparation
quiz. The model itself is **subject-agnostic**: it describes how to take a learner from zero to
passing a professional-level exam in any field. The worked examples come from the project it was
calibrated on — the Alibaba Cloud CAP quiz — where the voice and depth were settled with the owner
during the pilot and the first 567 records, written in one consistent style ("the reference build"). **Everything written from now on must be
indistinguishable from that build.** If your output reads differently from the exemplars quoted
below, it is wrong even if it is factually correct.

Read this whole file before authoring, then the exemplars named in §9. In the CAP project,
`content/STYLE.md` is the field contract (what fields exist, which HTML is allowed), this file is
the *teaching* contract (how they should sound and how deep they go), and `HANDOFF.md` §4a
summarises it.

**How to read the specifics.** Every rule below is stated for any field. Product names, tags,
file paths and numbers marked *CAP* are the worked example from the calibration project, not
part of the rule. The markup shown (`<p>`, `<h4>`, `<h5>`, `<q>`, `<i>`, `<b>`, `<code>`) is the
CAP app's HTML; another project keeps the same structure in whatever format it renders.

---

## 1. Who we are teaching

- Someone starting from **zero background in the field** who has to pass a **professional or
  high-level exam** in it. Assume they know none of the field's vocabulary — none of its products,
  components, acronyms or jargon — however basic those feel to a practitioner. (In the CAP quiz
  that meant: they do not know what a VPC, a POP, an object store, a listener or a trust policy is.)
- They are studying in short sessions, often on a phone, often tired. Every sentence must
  earn its place. Readability matters as much as accuracy.
- They will be sitting a **timed exam**. We teach the concept *and* how to recognise and
  dispatch the question fast under the clock (CAP: 50 questions in 90 minutes).
- They deserve the truth: when a practice source's answer key disagrees with the field's
  authoritative documentation, we say so plainly and show both, without sneering at either.

**Applying this model to a project** means fixing three things up front: the authoritative
source every fact must come from (CAP: alibabacloud.com/help), the exam's format and timing,
and how the project handles disagreeing answer keys (CAP: the dump key always scores and the
documented answer also scores, §5). Everything else in this document carries over unchanged.

The register is **a calm, expert tutor sitting next to the learner**: plain English, concrete,
decisive, encouraging by being clear rather than by being cheerful. Never condescending,
never chatty, never salesy.

---

## 2. The seven teaching principles

1. **Verdict first, reason second, context third.** The learner should know within five words
   whether an option is right and within one sentence *why*.
2. **One deciding fact per claim.** Each explanation is built around the single fact that
   settles it (*CAP:* "Layer 4 vs Layer 7", "budgets notify, they do not stop resources"). Supporting
   detail serves that fact or is cut.
3. **Gloss on first use, in a clause.** Every product, component or term of art gets a plain-English gloss the
   first time it appears *in that record* (*CAP:* "OSS (Alibaba Cloud's object storage, a bottomless
   folder for files)", "a retention policy (a WORM lock that stops anyone, even the owner,
   deleting objects for a set period)"). Never a separate defining sentence; never glossed twice
   in one record.
4. **Ground every fact in the authoritative source you actually read, quote only what decides.** Short verbatim fragments in
   `<q>…</q>` are used when the authoritative source's own words are the deciding fact — about one quote
   in every two option explanations, ~14 per lesson (reference build). Never decorative quotes, never long ones.
5. **Read the stem back to the learner.** Explanations and bridges point at the exact words in
   the question that trigger the answer (*CAP:* `the stem's <i>no HTTP inspection</i> is the hint`).
   Stem phrases are quoted in `<i>…</i>`; the authoritative source in `<q>…</q>`.
6. **Name options by what they say, never by letter.** Option letters differ between practice
   sources and the real exam. Refer to the content (*CAP:* "the Layer 7 product (ALB)", "the
   retention-policy option").
7. **Breathe.** Short paragraphs, one idea each. Sub-headings when a section walks through several
   mechanisms. A table when two or more things are commonly confused. Never a wall of text.
   The full readability rules, with the lesson skeleton and a before/after, are in §6c.

---

## 3. Why each option is right or wrong (`exp`)

**Target length:** 2–3 sentences, **median ~330 characters of text** (reference build: p10 274,
median 334, p90 410). Hard cap 600 including tags. Under 250 is usually too thin; over 450 is
usually doing the lesson's job.

**Shape:**

| Sentence | Job | Reference openers |
|---|---|---|
| 1 | Verdict word(s) + the deciding fact | "Correct:", "Incorrect.", "Possible but not the best answer.", "Different job.", a short domain-specific verdict (*CAP:* "Wrong layer."), or the dual-answer openers in §5 |
| 2 | Beginner context that makes the fact click, with the term glossed | what the thing *is* and *does*, tied back to the stem's words |
| 3 (optional) | Only for a near-miss: what the stem would need to say for this to be right | *CAP:* "It would fit only an existing classic deployment with modest traffic." |

**Exemplar (*CAP* C011, a load-balancer choice; every option):**

> **Correct:** NLB (Network Load Balancer) is the Layer 4 product built for this profile,
> <q>A next-generation Layer 4 load balancer for IoT and high-concurrency scenarios</q> that
> <q>Handles up to 100 million concurrent connections per instance</q> over TCP, UDP and TCPSSL.
> Layer 4 means it forwards packets without opening them, so there is no HTTP parsing and
> minimal added latency: every clause in the stem is an NLB clause.

> **Wrong layer.** ALB (Application Load Balancer) is <q>a Layer 7 load balancing service that
> handles HTTP, HTTPS, and QUIC traffic</q>, built to read HTTP requests and route on paths,
> headers and cookies. A game server talking raw UDP sends no HTTP, so ALB has no listener type
> for it; the stem's <i>no HTTP inspection</i> is the hint to rule it out.

> **Possible but not the best answer.** CLB (Classic Load Balancer) does have UDP listeners, but
> the stem asks for <i>millions of concurrent connections</i> and <i>the lowest possible
> latency</i>, while the documentation caps CLB at 1 million connections and says <q>ALB and NLB
> are recommended over CLB.</q> It would fit only an existing classic deployment with modest
> traffic.

> **Different job.** Global Accelerator (GA) is <q>a network acceleration service that routes
> traffic through Alibaba Cloud's global BGP network</q>, shortening the path for distant users.
> It does not spread connections across a pool of servers; it uses ALB, NLB, CLB or ECS
> instances as its endpoints, so it sits in front of a load balancer rather than being one.

What makes these work: each distractor gets a *specific* reason (not "this is not relevant"),
the wrong option is still explained respectfully so the learner learns what it *is* for, and
the stem's own words are reflected back.

---

## 4. Answer detail (`answer`)

**Target:** median **~290 characters**; opens with the answer **in bold by content**, then the
deciding reason in one or two sentences. Multiple-answer questions add a short `<ul>`, one item
per correct option with its reason.

> **NLB (Network Load Balancer).** It is the Layer 4 product for TCP and UDP that handles up to
> 100 million concurrent connections per instance with no HTTP processing in the path, which is
> precisely the gaming requirement of massive UDP concurrency at minimal latency.

---

## 5. When the answer key and the authoritative source disagree

Practice material often carries an answer key that the field's authoritative source does not
support. The teaching rule is the same in every field: **make both visible, attribute each to
its source, and never call the key "wrong"** — report what the authoritative source says and
let the learner see the difference. How the *quiz* scores the two is a project decision (*CAP:*
the exam-dump key always scores and the documented answer, stored as `alt`, also scores).

- Option in the key but not supported by the source → opens by attributing it: **"&lt;The key's
  source&gt; marks this correct."** then **"&lt;The authoritative source&gt;, however, says …"** with
  the deciding quote. (*CAP:* "The exam dump marks this correct. The documentation, however,
  says …")
- Option supported by the source but not in the key → opens **"&lt;The authoritative source&gt;
  supports this."** (*CAP:* "The documentation supports this.")
- The answer detail names both sets in one breath and says which the source supports; the
  key-only item is labelled as such (*CAP:* "(dump key only)").
- The disagreement note (*CAP:* `altNote`, shown in the ⚖️ banner) is 2–4 sentences: what the
  key marks, what the source says (quote), what that means for the answer.

**Exemplar (*CAP* K0166, option in the dump key only):**

> The exam dump marks this correct. The documentation, however, says the two buckets in a
> replication pair keep their own settings: <q>Both the source and destination buckets support
> independent configurations for versioning and retention policies.</q> A retention policy (a
> WORM lock that stops anyone, even the owner, deleting objects for a set period) stays on the
> bucket where you set it; CRR does not push it to the US and Asia copies, and a five-year lock
> would block the version clean-up the stem needs.

**When an option is right in principle but wrong in its particulars** — it borrows terms,
syntax, names or rules from a different vendor, product, standard, jurisdiction, edition or era,
or it invents them outright — say so in one clause, teach the correct element from the
authoritative source, and judge the option on its principle. The pattern is: *"The &lt;syntax /
term / figure&gt; is not &lt;the subject's&gt; (&lt;the real one&gt;), but the idea — &lt;the principle&gt; — is
the documented pattern."* Never accept invented particulars silently, and never let them alone
sink an option whose principle is the one the question tests.
(*CAP example:* an option written in AWS policy syntax — "The syntax is not Alibaba Cloud's
(RAM uses `acs:` ARNs and `sts:AssumeRole`), but the idea — a role scoped to one action with a
condition — is the documented pattern.")

---

## 6. Concept walkthrough = bridge + shared lesson

### 6a. The bridge (`bridge`)

**Target:** 2–4 sentences, median **~420 characters** (reference p10 347, p90 490); over ~450
split into two `<p>`. It answers: *which part of the lesson decides this question, and which
words in this stem point there?* A bridge that could sit under any question in the cluster is
a defect.

> This is the lesson's decision rule in its purest form: the stem says UDP, millions of
> connections and lowest latency, and those are the NLB trigger words in the comparison table.
> The phrase <i>no HTTP inspection</i> removes the Layer 7 product (ALB) outright, and the scale
> wording separates NLB from the classic Layer 4 option (CLB), whose documented ceiling is far
> lower.

### 6b. The lesson (one shared lesson per concept cluster; *CAP:* `content/lessons/<id>.json`)

**Target:** ~5,000 characters of HTML (reference median 5,088; accepted 3,500–5,200), median
**8 paragraphs, 3 `<h5>` sub-headings, 1 table, ~14 short doc quotes.** Five `<h4>` sections,
always in this order:

1. **What X is, in plain English** — two short paragraphs. The first names the thing and its
   parts in plain words with glosses. The second is **one everyday analogy** that maps onto the
   real terms, then returns to the authoritative source. (*CAP example:*)
   > Picture corner shops stocked from one warehouse: item on the shelf, you get it at once (a
   > **cache hit**); not on the shelf, the shop sends to the warehouse (a **cache miss** that
   > triggers **back-to-origin**, also called origin fetch).
2. **How it actually works** — one framing sentence (*CAP:* "Three things decide whether a POP
   can answer from cache."), then each mechanism under its own `<h5>` with its own short
   paragraph, the field's exact terms of art in `<b>`/`<code>` (the names the exam and the
   authoritative source actually use), and **one comparison `<table>`** of the things the exam
   likes to confuse.
3. **Decision rule** — one bold paragraph of the form *If the question says …, the answer is …*,
   covering the main branches.
4. **Beginner trap** — name the misunderstanding in the first sentence, kill it with a fact (and
   usually a quote) in the second. (*CAP example:*)
   > Treating the hit ratio as a capacity or speed problem. Bandwidth, QUIC, persistent
   > connections or URL signing change how fast or how safely bytes move, never whether a POP
   > already holds a usable copy under the right key.
5. **Related details worth banking** — 2–4 bullets, each a bold lead phrase then the fact, with a
   short quote where possible: the limits, defaults, thresholds, scopes, exceptions and
   cost/consequence details that exams like to test (*CAP:* quotas, defaults, region vs zone
   scope, billing shape).

---

### 6c. Paragraphing and sub-headers — the readability layer

The owner's rule: **"Breathe."** Content that is correct but delivered as a wall of text fails.
This layer is as much a part of the teaching model as the wording, and the build enforces part
of it (any `<p>` over 700 characters is rejected).

**Paragraph rules (every field, every lesson)**

- **One idea per paragraph.** When a paragraph starts a second idea, split it.
- **Target ≤ ~550 characters per `<p>`** (reference lessons: median 8 paragraphs per ~5,000-char
  lesson, i.e. ~450–600 characters each including tags). Split at a sentence boundary, never
  inside a `<q>`, `<b>` or `<i>`.
- **`exp`** is one `<p>` (2–3 sentences). **`bridge`** over ~450 characters becomes two `<p>`:
  first the stem-to-lesson link, then the trap or the deciding contrast. **`answer`** is a bold
  lead `<p>` plus, for multi-answer, a `<ul>` — never a list inside a `<p>`.
- Render with generous paragraph spacing and line height (*CAP app:* 14 px, 1.75); short
  paragraphs read as calm, long ones read as homework.

**Heading hierarchy inside a lesson**

| Level | Used for | Rendered as | Rules |
|---|---|---|---|
| `<h4>` | The five fixed sections | small uppercase blue label | Exact titles: "What X is, in plain English" · "How it actually works" · "Decision rule" · "Beginner trap" · "Related details worth banking" |
| `<h5>` | One mechanism / component / rule inside "How it actually works" (occasionally inside "Related details") | bold sub-heading in body colour | A short noun phrase named after the real thing (*CAP:* "The cache key", "The TTL (time to live)", "Edge logic"); no number, no trailing full stop; 2–4 per lesson (reference median 3) |
| `<table>` | The things the exam confuses | bordered grid | One per lesson, after the `<h5>` mechanisms; header row in plain words ("The question describes / Use / Why") |
| `<ul>` with bold lead | Banked details | bullets | Each bullet = `<b>Lead phrase.</b>` + one fact + optional short `<q>` |

**The lesson skeleton (copy this shape)**

```html
<h4>What X is, in plain English</h4>
<p>Name the thing and its parts, glossed.</p>
<p>One everyday analogy mapped onto the real terms, then a doc quote.</p>

<h4>How it actually works</h4>
<p>One framing sentence: "Three things decide whether …"</p>
<h5>Mechanism one</h5>
<p>What it is, its exact term of art, one quote.</p>
<h5>Mechanism two</h5>
<p>…</p>
<p>A second short paragraph only if the mechanism has a distinct second idea.</p>
<h5>Mechanism three</h5>
<p>…</p>
<table><thead><tr><th>The question describes</th><th>Use</th><th>Why</th></tr></thead><tbody>…</tbody></table>

<h4>Decision rule</h4>
<p><b>If the question says …, the answer is …; if …, …</b></p>

<h4>Beginner trap</h4>
<p>Name the misunderstanding. Kill it with one fact and a quote.</p>

<h4>Related details worth banking</h4>
<ul><li><b>Lead phrase.</b> Fact, short quote.</li> … 2–4 bullets</ul>
```

**Before / after — the case the owner rejected (*CAP*)**

Before (one `<p>` of ~1,700 characters, numbered mechanisms run together):

> Three mechanisms decide what a POP does with a request. **1. Cache expiration rules.** Set per
> Directory … **2. The cache key.** <q>By default, the cache key is the client's request URL…</q>
> If personalisation rides in the query string … **URL signing** adds a signature … **3. Edge
> logic.** EdgeScript runs … For content computed per request, make Function Compute … Each cache
> miss becomes a synchronous back-to-origin call … FC's asynchronous invocation instead …

After (same words, the reference shape — `cdn-dynamic-content-and-edge-logic`):

```html
<h4>How it actually works</h4>
<p>Three mechanisms decide what a POP does with a request.</p>
<h5>Cache expiration rules</h5>
<p>Set per <b>Directory</b> (path prefix) or <b>File Extension</b> (exact match), each with a TTL
(time to live) and a weight from 1 to 99, higher wins. For dynamic paths the docs say
<q>set the duration to 0 seconds (no cache)</q>; …</p>
<h5>The cache key</h5>
<p><q>By default, the cache key is the client's request URL, including any parameters.</q> …</p>
<p><b>URL signing</b> adds a signature and timestamp for access control; the POP restores the
original URL before caching, so it costs no hit ratio.</p>
<h5>Edge logic</h5>
<p><b>EdgeScript</b> runs <q>directly at points of presence (POPs)</q> for rewrites, … </p>
<p>Each cache miss becomes a synchronous back-to-origin call that answers the waiting user. …</p>
<table>…The question describes / Use / Why…</table>
```

What changed: the numbered labels became `<h5>` headings (number and full stop dropped), each
mechanism got its own paragraph, a distinct second idea (URL signing; sync vs async) got its own
short paragraph, and the comparison moved into a table. Not a word of the teaching changed.

**Inline emphasis, used sparingly and consistently**

- `<b>` — the first appearance of a key term of art in a lesson; the bold answer lead; bullet
  lead phrases. Not for emphasis in running prose.
- `<i>` — words quoted from the question stem.
- `<q>` — words quoted from the authoritative source.
- `<code>` — literal values, identifiers, codes, formulas, commands (*CAP:* `PutBucketLifecycle`,
  `?uid=`).

---

## 7. Spotting it on the exam (`tech`)

Reference medians: `spot` ~140, `traps` ~190, `fast` ~165, `pressure` ~170 characters; `keys` 5–6.

| Field | Job | Exemplar (*CAP* C011) |
|---|---|---|
| `spot` | Recognise the question type in five seconds | "A pick-the-load-balancer question whose stem is built from Layer 4 superlatives: UDP, millions of concurrent connections, lowest latency, no HTTP inspection." |
| `keys` | Trigger phrases as they appear in stems | UDP · millions of concurrent connections · lowest latency · no HTTP inspection · Layer 4 · gaming |
| `traps` | The bait and *why a beginner bites* | "CLB also supports UDP, so it tempts anyone who only remembers that ALB is HTTP-only; the scale wording is what points past CLB to NLB. Global Accelerator sounds fast and global but it accelerates the path to a load balancer rather than balancing anything." |
| `fast` | A reusable elimination rule, ~30 seconds | "Protocol decides the layer: HTTP, HTTPS, QUIC or gRPC means ALB; TCP or UDP at massive scale means NLB; CLB only when the stem says classic or legacy. Any acceleration or CDN product in a load-balancer-type question is a distractor." |
| `pressure` | The one thing to remember, what to drop first, when to move on | "If you can only remember one thing, remember UDP means NLB. Drop ALB and Global Accelerator instantly, and if torn between NLB and CLB, the words millions and lowest latency always favour NLB. Answer and move on, this is a point you should bank in under 30 seconds." |

`pressure` is where the reference build is most distinctive: it is **coaching**, written in the
second person, with a concrete triage order and a time cue. Thin `pressure` fields (*CAP:*
"Pick the NLB option.") are the most common drift — do not write them.

---

## 8. Do / don't

| Do | Don't |
|---|---|
| A specific verdict: "Different job." / "Possible but not the best answer." | "This option is incorrect because it is not the right choice." |
| Gloss in a clause: "&lt;term&gt; (&lt;plain-English meaning&gt;)" | A separate defining sentence, or glossing the same term twice |
| `<q>` the deciding fragment of the authoritative source | Long or decorative quotes; quoting pages you did not read |
| Point at stem words in `<i>` | Generic reasoning that ignores the stem |
| Attribute a disputed key to its source, then quote the authoritative source | "The key is wrong." / "This is a bad question." |
| Name options by content | "Option B", "the third choice" |
| One idea per paragraph; `<h5>` per mechanism | Numbered run-ons ("1. … 2. … 3. …") in one paragraph |
| Current official names and terms (note a rename only when the question depends on the old one) | Marketing adjectives, "seamless", "robust", "In conclusion" |
| Name borrowed or invented particulars and teach the real ones (§5) | Accept invented particulars silently |

---

## 9. Calibrate before you write

Every project names a small set of gold-standard exemplars — at least two lessons, one
single-answer record and one disagreement record — and every author reads them in full before
writing. For the CAP project they are:

- `content/lessons/cdn-caching-back-to-origin.json` — lesson structure, analogy, `<h5>` use, table
- `content/lessons/oss-storage-classes-lifecycle.json` — table-heavy lesson, banked details
- `content/q/C011.json` — single-answer record, every field
- `content/q/K0166.json` — dual-answer record, `altNote`, multi-answer `answer` list

Then, after writing your batch, compare one of your records side by side with the single-answer
exemplar (*CAP:* `C011.json`).
If yours is noticeably shorter in `bridge` or `pressure`, or your option explanations open
without a verdict word, revise before handing back.

### Self-check (every record)

- [ ] Each `exp` opens with a verdict and states the deciding fact in sentence 1.
- [ ] Median `exp` ~330 chars; none under ~250 or over 600.
- [ ] Every product, component or term of art glossed once, in a clause.
- [ ] At least one `<q>` fragment of the authoritative source where a fact decides the option.
- [ ] Bridge quotes stem words and names the lesson section that decides it (~420 chars).
- [ ] `pressure` is coaching: one thing to remember + triage order + time cue (~170 chars).
- [ ] Key/source disagreement: attributed openers; answer detail names both sets; disagreement note present.
- [ ] No option letters; no paragraph over ~550 chars; bridge over ~450 split into two `<p>`.
- [ ] Lesson follows the §6c skeleton: five `<h4>`, a framing sentence then 2–4 `<h5>` mechanisms, one table, bold-lead bullets.
- [ ] Every reference actually read, title exactly as the source shows it, deciding source first.
