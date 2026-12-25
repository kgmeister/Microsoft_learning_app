# Teaching model: how every explanation teaches

The contract for anyone, person or model, who writes or revises an explanation in Cert Quiz. `docs/BRIEF.md` has the
rules for sources and the file format. `docs/exemplar.md` is one finished question. Read all three before you write.

## 1. The reader

- **Tired.** They study after work, a few minutes at a time.
- **On a phone.** Four lines on a desktop fill half their screen.
- **New to the subject.** They know none of its vocabulary. Subnet, pod and tenant mean nothing yet.
- **Facing a timed exam.** About two minutes a question. They need the concept, and they need to recognize the question fast.

Three rules follow. Everything else in this file applies them.

1. **Every word earns its place.** Before you keep a sentence, ask what the reader loses without it. Filler, repeats and
   talk about the page lose nothing, so cut them. A reason or a basic idea loses a lot, so keep it.
2. **Start from zero, and explain.** Say the idea in everyday words first, then give it its name. A beginner needs the
   reason along with the fact.
3. **Tell each fact once**, in the part whose job it is.

## 2. Four parts, one job each

After the reader answers, the app shows four parts. Each one answers a different question.

| Part | The reader is asking | Its job | Size |
|---|---|---|---|
| Why each option is right or wrong | "Why is that one wrong?" | A verdict and the deciding fact, for every option | 2-3 sentences each |
| Answer detail | "So what's the answer?" | The answer and the one reason | 2-3 sentences |
| Concept walkthrough | "I don't know this topic. Teach me." | A real lesson: the basics, the idea, how it works and why, then this question | about 550 words, three to four phone screens |
| Spotting it on the exam | "How do I get this right fast next time?" | Clues, a first move, the trap | about 90 words, under one screen |

The walkthrough teaches and takes its time. The card coaches and is short. A decision rule or a trap belongs in the card,
so it stays out of the walkthrough. Theory belongs in the walkthrough, so it stays out of the card.

## 3. Voice

A sharp colleague explaining across a table: plain, direct, on the reader's side.

- Active voice, contractions, short sentences. Most run under 20 words.
- State what is true. Skip "not X, it's Y". Skip filler: "it's important to note", "one thing to keep in mind",
  "essentially", "in other words", "seamless", "robust", "in conclusion".
- No em-dashes and no spaced en-dashes. Use commas, colons, periods or parentheses.
- **Idea first, name second.** "Each running copy of your app is a **pod**" lands. "Pods (the smallest unit Kubernetes
  schedules)" makes the reader hold a new word while they wait for its meaning.
- **About six new terms a walkthrough**, each bold once. If the reader can answer without a term, use plain words and
  leave the term out.
- Name an option by what it says. Never by letter, id or position: the app shuffles them.
- Current product names. When the question uses an old one, give it once: "Azure AD (now Microsoft Entra ID)".

Inline marks:

| Mark | Means | Where |
|---|---|---|
| `<i>...</i>` | The question's exact words: stem, case study, options | Every part. The checker verifies them. |
| `<q>...</q>` | Microsoft Learn's exact words, 14 at most | One per source page per question. At most one in a walkthrough. None in a card. |
| `<b>...</b>` | The verdict sentence | Option explanations only. The other parts are markdown and use `**bold**`. |
| `<code>...</code>` | A literal value, command or name | Option explanations. The other parts use backticks. |

## 4. Concept walkthrough

**Job.** Teach the concept to someone who has never met it, well enough that they could explain it back and answer this
question's cousins. The reader opens this part when they want to learn, so give them a real lesson: about 550 words,
three to four phone screens.

Six sections at most, with these titles, in this order:

| Section | What goes in |
|---|---|
| `#### Start here` | The ground the question stands on, from zero: the two or three ideas it takes for granted, each said in everyday words before it gets its name. End on the problem that needs solving. |
| `#### What <X> is` | What the thing is and what it does about that problem. Then one everyday picture, when one maps cleanly onto the real parts. The title starts with "What": "What deploying to AKS means" is fine. |
| `#### How it works` | Three to five numbered steps. Each opens with a bold lead that makes the point by itself, then says what happens and why it matters. |
| `#### Don't mix it up with` | The lookalikes the options offer. One bullet each: bold name, what it's for, and why it does or doesn't fit here. Leave the section out when there are none. |
| `#### Back to this question` | Read the question's clues one at a time. Quote each in `<i>`, say what it means and what it rules out, and end on the answer by content. |
| `#### Also tested` | Optional. Up to four facts exams ask about this concept: a limit, a default, a cost. |

Rules:

- **Explain, don't just state.** "Traffic now travels on the Azure backbone" is a statement. A beginner also needs what
  changed and why it helps: where the traffic went before, and what the service can see now. Every step and every lookalike
  comes with its reason.
- **Start from zero.** Assume the reader knows none of the words in the question. "Start here" explains them. Keep these
  basics at first-chapter level: what a network, a container or a token is. Anything specific to the product comes from a
  page you read or from the checked text.
- **Open with the lesson.** No lead-in about the question. "Back to this question" does that at the end, once the reader
  has the idea.
- **Teach the subject, never the page.** No "the table below", "the second mechanism" or "this lesson".
- **Leave the coaching to the card.** No decision rule, no trap, no advice for the exam room. The card has them.
- **Drop the jargon, keep the idea.** A beginner can't use "next hop type `VirtualNetworkServiceEndpoint`". They can use
  "Azure adds a route". Keep the substance and say it in words they have.
- **Fit the question type.** A calculation shows the arithmetic as its steps. A procedure gives the order and why each
  step needs the one before. A code question shows the code in a block and explains the line that matters. A Yes/No series
  names what would work in "Back to this question".
- **One table at most**, three columns at most, and only to compare the same things on two or more properties. A bullet
  list reads better on a phone.
- **Length.** 450 to 700 words, which is 2,700 to 4,300 characters. The checker warns below 2,400 and above 4,600, and
  refuses above 5,400.

Example (AZ-104, a question that asks how VMs in one subnet reach a storage account privately):

```markdown
#### Start here

Your VMs live in a **virtual network**, your own private network inside Azure. It's cut into **subnets**, slices that each hold a group of machines. Inside, machines talk to each other on private addresses.

Azure Storage works differently. A **storage account** is a shared service that sits outside your network. It answers on a public address, and by default it accepts connections from any network. So when a VM saves a file, the request leaves your private network for a public door, and Storage can't tell your VMs from anyone else's.

The bank in this question wants two things: the traffic stays on Microsoft's own network, and the account is secured so that only its own subnet gets in.

#### What a service endpoint is

A **service endpoint** is a switch on a subnet that does both jobs. It gives the subnet a direct route to one kind of Azure service, and it lets that service recognize the subnet as the caller.

Picture a pharmacy on the ground floor of an apartment block. It keeps its street door, but residents of the third floor get an internal staircase straight down to it. The pharmacist can then lock the street door and serve only people who come down the stairs. The staircase is the endpoint, the floor is your subnet, and the locked street door is the storage firewall.

#### How it works

1. **You switch it on for the subnet.** You enable the endpoint for `Microsoft.Storage` on the subnet that holds the VMs. Azure adds a route, and traffic from that subnet to Storage now travels on the Azure backbone, Microsoft's own network.
2. **Storage can now see who's calling.** Before, a VM's request arrived from a public address, so Storage couldn't know where it came from. With the endpoint on, the VMs present their private addresses and Storage recognizes the subnet.
3. **You lock the account to that subnet.** The switch alone blocks nobody. On the storage account's firewall you add a **virtual network rule** that names the subnet. Everyone else gets refused.
4. **Credentials still count.** The network rule only decides who may knock. A caller from the allowed subnet still needs valid credentials to get at the data.

One thing stays as it was: the storage account keeps its public address. The endpoint changes the route and the guest list, and leaves the address alone.

#### Don't mix it up with

- **Private endpoint.** It gives the storage account a private IP address inside your own virtual network. With a service endpoint, the address stays public. Microsoft recommends the private endpoint for new designs, so expect it as the answer when both appear and the question asks for a private address.
- **VPN Gateway.** It joins a whole office network to Azure through encrypted tunnels that cross the public internet. These VMs are already in Azure, and the question rules out the internet.
- **ExpressRoute.** It also joins an office to Azure, on a private line that a provider sets up. It avoids the internet, which makes it tempting. There's no office in this question.
- **Application Gateway.** A load balancer for websites: it takes incoming web requests and sends them to the right servers. It doesn't help VMs reach out to storage.

#### Back to this question

Take the clues one at a time. <i>VMs in a specific subnet</i> tells you the client is already inside Azure and the setting belongs on a subnet. That removes VPN Gateway and ExpressRoute, which both start at an office. <i>Privately over the Azure backbone, not the public internet</i> tells you which road the traffic must take. A service endpoint is the subnet switch that puts it on that road, so it's the answer.

#### Also tested

- **It's free.** Service endpoints add no charge, which matters when a question asks for the lowest cost.
- **Subnets only.** Machines in an office can't use a service endpoint. To let them in, you allow their public IP addresses in the storage firewall.
- **Region scope.** `Microsoft.Storage` covers accounts in the network's own region. `Microsoft.Storage.Global` covers any region.
- **Rule limit.** One storage account takes up to 400 virtual network rules.
```

Two earlier versions of this lesson show both ways to miss. The first ran to 660 words. It opened with two paragraphs
about the question and its own layout, used terms such as "next hop type" without explaining them, and repeated its rule
and trap in the exam section. The second cut everything to 300 words and stated facts without their reasons. A beginner
learned little from either.

## 5. Spotting it on the exam

**Job.** A card the reader takes in within 15 seconds: what gives the question away, what to do first, what to avoid.
Every line is something to do or something to know. About 90 words, under one phone screen.

```markdown
> **Ask where the client sits. In Azure, it's an endpoint. In an office, it's a gateway.**

**Clue → answer**

- <i>specific subnet</i> + <i>Azure backbone</i> → **service endpoint**
- the service needs a private IP → **private endpoint**
- the client is on-premises → **VPN Gateway or ExpressRoute**

**First move.** Cross out Application Gateway. It handles web requests coming in, and nothing here is a website.

**The trap.** ExpressRoute also avoids the internet, so it feels right. It starts at an office, and these VMs are already in Azure.
```

| Part | What goes in |
|---|---|
| `> **...**` the line to remember | The one fact or question that settles this family of questions. A full sentence, under 110 characters. It states the rule. It never describes the question. |
| `**Clue → answer**` | Two to four lines, each `clue → **answer**`. Line one is this question, with its own words in `<i>`. The others are its nearest cousins: change the clue, show how the answer flips. |
| `**First move.**` | What to do first: cross out the easy wrong options with a reason of a few words, lock in the sure half of a matching question, or read the solution line before the scenario. |
| `**The trap.**` | The tempting wrong answer and the fact that kills it. It never repeats an option from First move. |
| `**In the exam.**` | Only on a two-answer or disputed question: which answer to choose in the real exam, and why. |

Never in a card:

- A description of the question ("A pick-the-feature question where..."). The reader can see the question.
- A time cue or a send-off ("bank it in under 30 seconds", "move on").
- Theory, or a quote from Learn. Those live in the walkthrough and the option explanations.
- A rule that only holds for this question. Write "usually" when Learn says usually. Keep "always" and "never" for when
  Learn says so.

By question type:

| Type | Clue lines | First move |
|---|---|---|
| Single or multi-select | The deciding words → the option | Cross out the easy wrong options |
| Yes/No series | The goal plus this solution → **Yes** or **No**, then what would flip it | Read the goal and the solution line before the scenario |
| Matching, drag and drop | Each prompt's deciding words → its match | Lock in the sure pair |
| Ordering | The situation → the sequence in a few words | Fix the first and last step, drop the tiles that don't belong |
| Case study | The requirement line in the case → the answer | Say which line of the case to find |

## 6. Option explanations and answer detail

**Option explanation** (`### exp <id>`), one for every option:

- It opens with one bold sentence: a verdict and the deciding fact. "Correct: ...", "Different job: ...", "Wrong tier: ...",
  "Possible but not the best answer: ...". Yes/No: "Correct: no, ...". Matching: "Fits <prompt>: ..." or "Not used: ...".
  Ordering: "Step 2: ..." or "Not in the sequence: ...".
- Then one or two sentences: what the thing is for, tied to the question's words in `<i>`.
- A wrong option still teaches. Say what it's really for, and what the question would have to say for it to win.
- 250 to 450 characters. 130 to 280 when the question has eight or more options.

> <b>Different job: VPN Gateway links whole networks, usually an office to Azure.</b> It builds encrypted tunnels that
> cross the public internet between an on-premises VPN device and a virtual network. The VMs here already sit in Azure and
> only need a route to storage, and the stem says <i>not the public internet</i>, so a tunnel solves a problem this team
> doesn't have.

**Answer detail** (`### answer`): the answer in bold, by content, then the deciding reason in one or two sentences, about
290 characters. Multi-select adds a list, one line per correct option. Matching is a list of `**prompt**: answer,
because ...`. Ordering is a numbered list.

## 7. When the key and Microsoft Learn disagree

Show both, say where each comes from, and never call a key wrong. `docs/BRIEF.md` has the table that decides the verdict.

- **Two answers accepted** (`dual-accepted`). Learn's option opens "Correct: Microsoft Learn backs this, ...". The source's
  option opens "The source's key marks this, and this bank accepts it too." and then says what Learn says. The answer ends
  with a paragraph that starts `⚖️ **Two answers accepted.**`.
- **Disputed.** Give each reading to its source. The answer ends with `⚖️ **Where the sources disagree.**`.
- **Corrected.** The answer ends with `✏️ **Corrected.**`: what the earlier answer was and what Learn says.
- The card of a two-answer or disputed question adds `**In the exam.**`.
- **Right idea, wrong particulars.** When an option has the right idea but borrows a name or syntax from another product,
  say so in a clause, give the real one, and judge the option on its idea.

## 8. Facts

- Microsoft Learn is the authority. GH-300 and GH-600 may also cite GitHub Docs, and GH-600 the VS Code documentation.
- **New question:** every fact comes from a page you read in this session. **Rewrite:** every fact comes from the
  question's checked text. Nothing about the product comes from memory. The plain basics in "Start here" are the one
  exception (part 4).
- No number, limit, default, date or name you can't point to.
- A picture is a claim too. If the everyday picture implies something false about the product, drop the picture.
- When the checked text looks wrong or out of date, check it on Learn, fix it, and say so in your report.

## 9. Before you hand in

Run the checker. Then read your text in a narrow window and ask:

- [ ] Would a beginner follow the walkthrough without looking anything up?
- [ ] Does "Start here" explain every idea the question takes for granted?
- [ ] Does every step and every lookalike come with its reason?
- [ ] Does the walkthrough leave rules and traps to the card?
- [ ] For each sentence you kept, can you say what the reader would lose without it?
- [ ] Is every line of the card something to do or something to know?
- [ ] Are the clues on line one the question's own words?
- [ ] Do First move and The trap name different options?
- [ ] Does every fact come from a page you read, or from the checked text?
- [ ] Side by side with `docs/exemplar.md`, does yours read like the same author?
