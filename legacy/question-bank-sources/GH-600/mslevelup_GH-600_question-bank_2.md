# MS Level Up GH-600 Practice Set, Batch 2: Question Bank

## Header

**Exam:** GH-600, batch 2 (60 questions)

**Source of answers:** My own analysis for every question, except 20/60, where the portal results screen supplied the key. No other portal keys were shown.

**Option numbering:** Options are numbered by on-screen order, top to bottom, starting at 1. The portal shows no labels. For matching questions, Column A items and Column B choices keep their portal numbers and letters, and the portal's own answer options (mapping strings) are numbered by position.

**Multi-select counts:** The portal gives no count for "Select all that apply". The counts in the answers below come from my own analysis.

**Repeat pairs:**
- 1/60 and 56/60: same matching question with relettered Column B. Same mapping by choice text.
- 21/60 and 38/60: same true/false with reworded stem. Same answer (True).
- 43/60 and 44/60: same question with reordered options. Answer by option text: "Only after the plan has been validated".

**Related questions (not repeats):**
- 32/60 and 53/60: same conflict scenario. 32/60 carries the Contoso case study with different option wording, and 53/60 has no case study.
- 10/60 and 40/60: both about Security Agent recovery, asked in opposite forms.
- 2/60, 48/60 and 50/60: governance as an ongoing lifecycle, asked as true/false in different forms.

**Flagged items:**
- 8/60: options 2 and 3 show identical text ("1-a, 2-c, 3-b").
- 20/60: malformed. Column A is missing, the control renders as multi-select, and the portal key is a single answer, "Coordinates the workflow". My own answer (all five options) scored 0 out of 1. Treat the stem as unrecoverable.
- 22/60: option 1 contains a typo, "2-v" (sic), so it is invalid by construction.
- 46/60: option 4 is rendered "1-a 2-c, 3-b, 4-b" (sic), with a missing comma and choice b used twice.
- 20/60 results screen order: the portal's results screen lists the choices in a different order from the test screen, so the key is mapped by option text.

---

## Shared case studies

Verified identical across the questions listed for each.

### CASE STUDY 1 – ZAVA (questions 6, 9, 24, 25, 30, 31)

### Company Background
ZAVA is a mid-size retail technology company that maintains internal tooling and customer-facing services in GitHub. Engineering leadership has approved a pilot to introduce agentic AI into the software development lifecycle to reduce repetitive engineering work while preserving governance and human accountability.

### Current Environment
All ZAVA source code is hosted in GitHub repositories, and pull requests are the established unit of contribution for both human developers and any future agents. Release branches already carry branch protection rules. Several teams also operate internal enterprise systems and APIs that a future agent may need to reach.

### Technologies Used
GitHub repositories and pull requests; GitHub Actions; an agent following the Plan → Act → Evaluate lifecycle; MCP (Model Context Protocol) for tool discovery and invocation (MCP Client, MCP Server, and Agent roles); self-hosted infrastructure for internal enterprise system access; protected environments for production deployments.

### Business Requirements
- Reduce repetitive engineering work through agent automation without sacrificing code quality.
- Allow a single pilot agent to independently propose repository changes for one service.
- Ensure engineering leadership can review and approve the agent's proposed plan before any code changes are executed.
- Keep accountability for approved changes with people, not the AI agent.

### Technical Requirements
- The agent must follow the Plan → Act → Evaluate lifecycle and produce a reviewable planning artifact before taking any action.
- Because the underlying model cannot directly interact with external systems, the agent must use tools to read repository content, run workflows, and open pull requests.
- Tool access must be implemented through MCP: an MCP Client requests available tools, an MCP Server exposes tools and resources, and the agent selects and invokes them.
- The execution environment must match the task: GitHub Actions for repository automation, self-hosted infrastructure for internal enterprise system access, and protected environments for anything reaching production.
- The agent's execution scope must be restricted to a specific repository and specific branches, with clear boundaries on which files or directories it may modify.

### Security Requirements
- Apply least-privilege access: separate read-only operations (searching repository files, analyzing issues) from write operations (creating branches, opening pull requests), and grant only what the current task requires.
- Validate tool responses before the agent continues execution, and avoid connecting tools that are not required for the task.
- Store any credentials the agent's tools need in managed secret stores rather than hardcoding them.
- Require pull request review and branch protection before any agent-authored change can merge, and require environment approval before anything reaches production.
- Maintain audit logs of all agent actions for traceability.

### Challenges
- An earlier informal proof-of-concept combined planning and execution in a single step with no review point, and granted the pilot agent broad repository permissions "just in case" — leadership wants this pattern avoided going forward.
- Some engineers are unsure which execution environment (GitHub Actions, self-hosted infrastructure, or a protected environment) is appropriate for a given task.
- There is uncertainty about how to prevent the agent from acting on tool responses that have not been verified as trustworthy.

### Proposed Solution Context
ZAVA will pilot a single agent scoped to one repository. The agent will generate a structured, human-reviewable plan for each requested change, and only after a designated reviewer approves the plan will the agent be allowed to act, using MCP-registered tools scoped to least-privilege permissions. Repository automation tasks will run in GitHub Actions, tasks touching internal enterprise systems will run on self-hosted infrastructure, and any change destined for production will require a protected environment with required approvals. All agent-authored changes will route through the standard pull request model, with branch protection and audit logging in place throughout.

### CASE STUDY 2 – Contoso (questions 1, 3, 13, 32, 40, 48)

### Company Background
Contoso is a larger enterprise that has already deployed a multi-agent system into production, using specialized agents (Planner, Developer, Tester, Security, and Reviewer) coordinated through GitHub. After several months of operation, Contoso is now addressing reliability, coordination, and governance issues and wants to formalize its evaluation, memory management, and guardrail practices.

### Current Environment
Contoso runs a hierarchical multi-agent architecture in which an orchestrator agent assigns work to specialized agents and tracks progress across the workflow. Agents coordinate through GitHub-native artifacts — pull requests, issues, workflow outputs, and repository files — rather than free-form messaging. The system has been running long enough that some agents' accumulated context has grown very large.

### Technologies Used
GitHub Actions-based orchestration; GitHub-native coordination artifacts (Pull Requests, Issues, Workflow Outputs, Repository Files); persisted agent state stored outside the model and resumed after significant steps; GitHub Governance Controls (Rulesets, Branch Protection, CODEOWNERS, Required Checks, Environments).

### Business Requirements
- Reduce production incidents caused by agent coordination failures and stale or drifted context.
- Ensure every agent decision remains explainable and traceable for compliance reviews.
- Continuously improve agent behavior based on evidence from evaluation, not assumptions.
- Ensure governance controls evolve alongside the agent system rather than being treated as a one-time setup.

### Technical Requirements
- When two agents' pull requests conflict and automated validation cannot resolve the disagreement, the conflict must be escalated to a human reviewer rather than merged automatically.
- If a specialized agent (for example, the Security Agent) fails mid-workflow, recovery must preserve previous outputs, capture failure details, and retry with updated context — never restart the entire workflow from the beginning.
- Agent memory must be treated as curated knowledge rather than a full conversation transcript, with stale or irrelevant information removed regularly and long conversations summarized to prevent context drift.
- Durable agent state — completed tasks and decisions, pending actions and dependencies, intermediate results, tool execution history, and validation outcomes — must be captured as artifacts so workflows can resume without repeating completed work.
- Agent performance must be evaluated on both the final outcome and the execution process, using signals such as task success, accuracy, tool usage, efficiency, and policy compliance.

### Security Requirements
- Route pull requests touching sensitive paths to the correct reviewers using CODEOWNERS, and require passing status checks before merge.
- Require Environment approvals for any change reaching production.
- Prevent unsafe agent actions before execution — such as accessing unauthorized resources or bypassing required reviews — rather than only detecting them afterward.
- Review agent permissions regularly, and use enforced GitHub-native technical controls instead of relying only on instructions given to the agent.
- Maintain audit logs and workflow history, and review them regularly rather than treating governance as a one-time activity.

### Challenges
- Two agents recently submitted pull requests that repeatedly conflicted because they modified the same files, and automated validation could not determine which change was correct.
- The Security Agent failed mid-workflow last month, and the on-call engineer's first instinct was to restart the entire pipeline from scratch, discarding all completed work.
- An audit found that one long-running agent's response quality had degraded over time, traced to a growing accumulation of outdated memories and irrelevant retrieved context.
- A governance review found that some teams were relying solely on instructions given to the agent (for example, "please don't touch production files") instead of enforced technical controls.

### Proposed Solution Context
Contoso will formalize a recovery strategy for specialized-agent failures that preserves completed progress and escalates unresolved validation conflicts to human reviewers instead of auto-merging or restarting workflows. Memory lifecycle management will be introduced to periodically prune stale or incorrect memories and summarize long conversations, curbing context drift. Evaluation will be redesigned to score both outcomes and process using the five defined signals, feeding a continuous measure → identify → apply → test → monitor tuning cycle grounded in evidence. Governance will shift from prompt-based instructions to enforced GitHub-native controls (CODEOWNERS, Required Checks, Environments, Rulesets), with regular permission reviews and audit-log inspection treated as an ongoing lifecycle rather than a one-time setup.

---

## Questions

### Question 1/60
**Case study:** CASE STUDY 2 – Contoso (see shared section)
**Type:** matching
**Instruction line:** Select the correct response:

As part of its evaluation redesign, Contoso is classifying agent failures using its failure-analysis approach. Match each failure type (Column A) to its example (Column B).

Column A:
1. Reasoning error
2. Tool misuse
3. Context issue
4. Environment issue

Column B:
a. Wrong API or command selected
b. Missing or outdated information
c. Incorrect implementation approach
d. Permission or configuration failure

Options:
1. 1-c, 2-a, 3-b, 4-d
2. 1-b, 2-d, 3-c, 4-a
3. 1-d, 2-b, 3-c, 4-a
4. 1-a, 2-b, 3-c, 4-d

**Correct answer:** Option 1
- Reasoning error: Incorrect implementation approach
- Tool misuse: Wrong API or command selected
- Context issue: Missing or outdated information
- Environment issue: Permission or configuration failure

### Question 2/60
**Type:** true/false
**Instruction line:** Select the correct response:

Per the deck, governance should be treated as a one-time setup activity completed before an agent's initial deployment.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 3/60
**Case study:** CASE STUDY 2 – Contoso (see shared section)
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Contoso's governance review identified practices that need to be corrected. Based on the case study's challenges and security requirements, which of the following are practices Contoso needs to move away from? (Select all that apply)

Options:
1. Treating governance as a one-time activity instead of an ongoing lifecycle
2. Reviewing agent permissions regularly
3. Relying only on prompt instructions instead of enforced technical controls
4. Escalating unresolved pull request conflicts to human reviewers

**Correct answer:** Options 1 and 3

### Question 4/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each evaluation metric (Column A) to what it measures, per the deck's "Designing Evaluation Signals" table (Column B).

Column A:
1. Task Success
2. Accuracy
3. Tool Usage
4. Efficiency
5. Policy Compliance

Column B:
a. Correctness of results
b. Appropriate tool selection
c. Goal completion
d. Adherence to organizational rules
e. Time and resource consumption

Options:
1. 1-c, 2-a, 3-b, 4-e, 5-d
2. 1-d, 2-b, 3-a, 4-c, 5-e
3. 1-b, 2-e, 3-d, 4-a, 5-c
4. 1-a, 2-e, 3-d, 4-b, 5-c

**Correct answer:** Option 1
- Task Success: Goal completion
- Accuracy: Correctness of results
- Tool Usage: Appropriate tool selection
- Efficiency: Time and resource consumption
- Policy Compliance: Adherence to organizational rules

### Question 5/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Per the deck's "Architecture Best Practices," which of the following are recommended when designing agent architecture? (Select all that apply)

Options:
1. Continuously evaluate and improve agent performance
2. Design integrations around well-defined interfaces
3. Prefer modular components over monolithic designs
4. Delay governance until after the architecture is finalized and deployed

**Correct answer:** Options 1, 2 and 3

### Question 6/60
**Case study:** CASE STUDY 1 – ZAVA (see shared section)
**Type:** single-select
**Instruction line:** Select the correct response:

ZAVA's earlier proof-of-concept let the pilot agent execute changes immediately after planning, with no review step in between. Which practice from ZAVA's technical requirements most directly corrects this specific gap?

Options:
1. Running the agent exclusively inside a protected environment
2. Registering additional MCP servers for the agent to use
3. Requiring the agent to produce a reviewable plan and obtaining approval before any action is taken
4. Granting the agent read-only access to every repository

**Correct answer:** Option 3

### Question 7/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

A reviewer is auditing a multi-agent design for common mistakes. Which of the following does the deck identify as a common design pitfall? (Select all that apply)

Options:
1. Sharing excessive permissions across agents
2. Running agents without observability
3. Isolating each agent's execution using dedicated branches
4. Building one "super agent" instead of specialists

**Correct answer:** Options 1, 2 and 4

### Question 8/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each stage (Column A) to its purpose, per the deck's "Planning, Reasoning, and Action" table (Column B).

Column A:
1. Planning
2. Reasoning
3. Action

Column B:
a. Analyze options and make decisions
b. Define the tasks and execution strategy
c. Execute approved changes using tools

Options:
1. 1-b, 2-a, 3-c
2. 1-a, 2-c, 3-b
3. 1-a, 2-c, 3-b
4. 1-a, 2-b, 3-c

**Correct answer:** Option 1
- Planning: Define the tasks and execution strategy
- Reasoning: Analyze options and make decisions
- Action: Execute approved changes using tools

**Flag:** Options 2 and 3 show identical text.

### Question 9/60
**Case study:** CASE STUDY 1 – ZAVA (see shared section)
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Per ZAVA's security requirements, which of the following controls must be in place before an agent-authored change can reach production? (Select all that apply)

Options:
1. Environment approval before the change reaches production
2. Audit logging of the agent's actions
3. Pull request review and branch protection before merge
4. Unrestricted write access for the agent to simplify implementation

**Correct answer:** Options 1, 2 and 3

### Question 10/60
**Type:** single-select
**Instruction line:** Select the correct response:

In the deck's Multi-Agent Recovery example, a Security Agent fails mid-workflow. Which of the following actions is NOT part of the deck's recommended recovery sequence for this scenario?

Options:
1. Capture failure details
2. Retry with updated context, escalating if validation cannot complete
3. Preserve previous outputs
4. Restart the entire workflow from the beginning

**Correct answer:** Option 4

### Question 11/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Per the deck's "Risks of Agentic AI" and "Common Agent Design Mistakes," which of the following does the deck warn against? (Select all that apply)

Options:
1. Combining planning and execution into a single step
2. Improper permissions that can expose sensitive resources
3. Reviewing a proposed plan before execution begins
4. Automating high-risk actions without approval

**Correct answer:** Options 1, 2 and 4

### Question 12/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each element every agent should define (Column A) to its description, per the deck's "Defining Agent Objectives" (Column B).

Column A:
1. Required inputs
2. Expected outputs
3. Success criteria

Column B:
a. How completion of the task is measured
b. What must be provided before execution starts
c. The artifacts the agent is expected to generate

Options:
1. 1-a, 2-b, 3-c
2. 1-c, 2-b, 3-a
3. 1-c, 2-a, 3-c
4. 1-b, 2-c, 3-a

**Correct answer:** Option 4
- Required inputs: What must be provided before execution starts
- Expected outputs: The artifacts the agent is expected to generate
- Success criteria: How completion of the task is measured

### Question 13/60
**Case study:** CASE STUDY 2 – Contoso (see shared section)
**Type:** true/false
**Instruction line:** Select the correct response:

Per Contoso's technical requirements, agents should retain a complete, permanent transcript of every conversation so that maximum context is always available for future tasks.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 14/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

A Planner Agent is handing off an implementation plan to a Developer Agent. Which of the following are listed in the deck as requirements for an effective agent handoff? (Select all that apply)

Options:
1. Define clear inputs and outputs between agents
2. Allow agents to exchange informal, free-text messages instead of structured data
3. Preserve decisions and intermediate results
4. Validate outputs before passing work forward

**Correct answer:** Options 1, 3 and 4

### Question 15/60
**Type:** true/false
**Instruction line:** Select the correct response:

The deck recommends preventing unsafe agent actions before execution through technical controls, rather than relying solely on detecting violations after they occur.

Options:
1. True
2. False

**Correct answer:** Option 1 (True)

### Question 16/60
**Type:** single-select
**Instruction line:** Select the correct response:

An agent is midway through a multi-step task. Per the deck's "Characteristics of Agentic AI," what does it do immediately after completing a step and before moving to the next one?

Options:
1. Restarts the entire task from the beginning
2. Escalates automatically to a human reviewer
3. Adapts its plan without reviewing the result
4. Evaluates the outcome of that step

**Correct answer:** Option 4

### Question 17/60
**Type:** true/false
**Instruction line:** Select the correct response:

Per the deck, GitHub Actions automate validation and deployment activities as part of GitHub's role as the system of record and control plane.

Options:
1. True
2. False

**Correct answer:** Option 1 (True)

### Question 18/60
**Type:** true/false
**Instruction line:** Select the correct response:

The deck's best practice for plan validation recommends executing an agent's plan immediately after it is generated, before any review, in order to save time.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 19/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Which of the following are listed in the deck as characteristics of Agentic AI? (Select all that apply)

Options:
1. Adapts when conditions or requirements change
2. Requires continuous user input for every action
3. Breaks complex goals into smaller, manageable tasks
4. Selects the appropriate tools for each step

**Correct answer:** Options 1, 3 and 4

### Question 20/60
**Type:** malformed (stem says matching, control shows checkboxes)
**Instruction line:** Select the correct response(s):

Match each agent architecture component (Column A) to its function (Column B).

Column A is not shown in the portal.

Options:
1. Maintains context
2. Generates reasoning and decisions
3. Coordinates the workflow
4. Breaks goals into tasks
5. Executes external actions

**Correct answer (portal key):** "Coordinates the workflow", which is option 3 in the on-screen order above.

**Portal results screen (verbatim):** Question 20. "Match each agent architecture component (Column A) to its function (Column B)." Choices listed as: Coordinates the workflow, Generates reasoning and decisions, Maintains context, Breaks goals into tasks, Executes external actions. Response shown: all five choices. Correct answer: Coordinates the workflow. Score: 0 out of 1.

**Flag:** My answer was options 1, 2, 3, 4 and 5 (all five), scored 0 out of 1. The key accepts one answer only.

### Question 21/60
**Type:** true/false
**Instruction line:** Select the correct response:

Per the deck's Human-in-the-Loop guidance, accountability for agent actions remains with people, not with the AI agents themselves.

Options:
1. True
2. False

**Correct answer:** Option 1 (True)

### Question 22/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each stage of the Agent Lifecycle (Column A) to what it does (Column B).

Column A:
1. Plan
2. Act
3. Evaluate

Column B:
a. Executes approved tasks using the appropriate tools
b. Defines the tasks required to achieve the objective
c. Verifies results against the defined success criteria

Options:
1. 1-c, 2-v, 3-a (sic)
2. 1-b, 2-a, 3-c
3. 1-a, 2-b, 3-c

**Correct answer:** Option 2
- Plan: Defines the tasks required to achieve the objective
- Act: Executes approved tasks using the appropriate tools
- Evaluate: Verifies results against the defined success criteria

**Flag:** Option 1 contains the typo "2-v" (sic).

### Question 23/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

A team is deciding what to persist so a multi-agent workflow can survive a restart without losing progress. Per the deck's "Capturing Agent State as Artifacts" guidance, which of the following should durable state capture? (Select all that apply)

Options:
1. A complete, permanent transcript of every prior conversation
2. Completed tasks and decisions
3. Validation outcomes
4. Tool execution history

**Correct answer:** Options 2, 3 and 4

### Question 24/60
**Case study:** CASE STUDY 1 – ZAVA (see shared section)
**Type:** single-select
**Instruction line:** Select the correct response:

ZAVA's pilot agent needs to query an internal enterprise system (not a public repository or a production service) as part of a workflow step. Per ZAVA's technical requirements, which execution environment should this specific task use?

Options:
1. Self-hosted infrastructure
2. Whichever environment is fastest to configure
3. GitHub Actions
4. A protected environment

**Correct answer:** Option 1

### Question 25/60
**Case study:** CASE STUDY 1 – ZAVA (see shared section)
**Type:** matching
**Instruction line:** Select the correct response:

ZAVA is implementing tool access through MCP. Match each MCP role (Column A) to its function in ZAVA's design (Column B).

Column A:
1. MCP Client
2. MCP Server
3. Agent

Column B:
a. Selects and invokes the tools needed for the current task
b. Requests the tools that are available
c. Exposes the tools and resources the agent can use

Options:
1. 1-c, 2-b, 3-a
2. 1-b, 2-a, 3-c
3. 1-b, 2-c, 3-a
4. 1-a, 2-c, 3-b

**Correct answer:** Option 3
- MCP Client: Requests the tools that are available
- MCP Server: Exposes the tools and resources the agent can use
- Agent: Selects and invokes the tools needed for the current task

### Question 26/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Per the deck's "Human-in-the-Loop" guidance, which of the following are stated as part of keeping humans involved in agent workflows? (Select all that apply)

Options:
1. Humans define objectives and approve important decisions
2. Accountability shifts to the AI agent once it is deployed
3. Reviews ensure code quality and security before deployment
4. Protected branches prevent unauthorized changes

**Correct answer:** Options 1, 3 and 4

### Question 27/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Which of the following does the deck identify as a risk of Agentic AI? (Select all that apply)

Options:
1. Agents remove the need for organizational governance controls
2. Agents may produce incorrect or incomplete solutions
3. Improper permissions can expose sensitive resources
4. External tools may introduce security or compliance risks

**Correct answer:** Options 2, 3 and 4

### Question 28/60
**Type:** single-select
**Instruction line:** Select the correct response:

An agent produces a logically sound plan and has the correct tools available, but at execution time it invokes the wrong API endpoint to complete the task. Per the deck's "Common Root Causes" table for agent failure analysis, which failure type does this best represent?

Options:
1. Environment issue
2. Tool misuse
3. Context issue
4. Reasoning error

**Correct answer:** Option 2

### Question 29/60
**Type:** true/false
**Instruction line:** Select the correct response:

The deck states that multi-agent architectures should avoid assigning clear responsibilities to individual agents so that the system remains flexible.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 30/60
**Case study:** CASE STUDY 1 – ZAVA (see shared section)
**Type:** true/false
**Instruction line:** Select the correct response:

Per ZAVA's technical requirements, a task that automates repository actions such as creating a branch or opening a pull request should run in GitHub Actions.

Options:
1. True
2. False

**Correct answer:** Option 1 (True)

### Question 31/60
**Case study:** CASE STUDY 1 – ZAVA (see shared section)
**Type:** true/false
**Instruction line:** Select the correct response:

Per ZAVA's security requirements, the pilot agent should be granted broad repository permissions upfront so that future tasks won't require reconfiguration.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 32/60
**Case study:** CASE STUDY 2 – Contoso (see shared section)
**Type:** single-select
**Instruction line:** Select the correct response:

Two of Contoso's agents submit pull requests that repeatedly conflict because they change the same files, and automated validation cannot determine which change is correct. Per Contoso's technical requirements, what should happen next?

Options:
1. Disable branch protection so either agent's change can overwrite the other
2. Re-run both agents simultaneously until they happen to agree
3. Automatically merge whichever pull request passed its checks first
4. Escalate the unresolved conflict to a human reviewer

**Correct answer:** Option 4

### Question 33/60
**Type:** single-select
**Instruction line:** Select the correct response:

Per the deck's guidance on defining agent objectives, what should be established before an agent is allowed to begin autonomous execution?

Options:
1. The size of the target repository
2. The number of tools the agent has access to
3. Measurable outcomes
4. The agent's underlying model version

**Correct answer:** Option 3

### Question 34/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each GitHub-native governance control (Column A) to its purpose (Column B).

Column A:
1. Rulesets
2. Branch Protection
3. CODEOWNERS
4. Required Checks
5. Environments

Column B:
a. Protect deployments with approvals
b. Enforce repository policies
c. Protect critical branches
d. Require designated reviewers
e. Validate changes before merging

Options:
1. 1-b, 2-c, 3-d, 4-e, 5-a
2. 1-a, 2-d, 3-b, 4-c, 5-e
3. 1-c, 2-a, 3-d, 4-e, 5-b
4. 1-d, 2-c, 3-e, 4-b, 5-a
5. 1-a, 2-b, 3-c, 4-d, 5-e

**Correct answer:** Option 1
- Rulesets: Enforce repository policies
- Branch Protection: Protect critical branches
- CODEOWNERS: Require designated reviewers
- Required Checks: Validate changes before merging
- Environments: Protect deployments with approvals

### Question 35/60
**Type:** single-select
**Instruction line:** Select the correct response:

A team is separating an agent's responsibilities into distinct stages, per the deck's "Planning, Reasoning, and Action" model. Which stage is responsible for analyzing options and making decisions?

Options:
1. Planning
2. Action
3. Reasoning
4. Evaluation

**Correct answer:** Option 3

### Question 36/60
**Type:** single-select
**Instruction line:** Select the correct response:

An agent must carry information forward across multiple steps of a long-running workflow so that earlier decisions and context are not lost. Which building block of an agent's architecture is directly responsible for this?

Options:
1. Tools
2. Model
3. Memory
4. Orchestrator

**Correct answer:** Option 3

### Question 37/60
**Type:** true/false
**Instruction line:** Select the correct response:

Per the deck, combining planning and execution into a single step is a recommended way to improve an agent's efficiency.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 38/60
**Type:** true/false
**Instruction line:** Select the correct response:

Statement: According to the deck, accountability for agent-generated work remains with people, not with AI agents.

Options:
1. True
2. False

**Correct answer:** Option 1 (True)

**Repeat of 21/60** (reworded stem, same answer).

### Question 39/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

A team is reviewing how GitHub functions as the system of record and control plane for agentic development. Which capabilities does the deck attribute to GitHub in this role? (Select all that apply)

Options:
1. Repositories provide the source of truth for code and documentation
2. Audit history provides visibility into every agent action
3. GitHub removes the need for human reviewers on agent-generated pull requests
4. GitHub Actions automate validation and deployment activities

**Correct answer:** Options 1, 2 and 4

### Question 40/60
**Case study:** CASE STUDY 2 – Contoso (see shared section)
**Type:** single-select
**Instruction line:** Select the correct response:

Contoso's Security Agent fails mid-workflow, and the on-call engineer's instinct is to restart the entire pipeline from the beginning. Per Contoso's technical requirements, what should the recovery process do instead?

Options:
1. Skip the Security Agent's task and continue with the next agent
2. Restart the entire workflow from the beginning to guarantee consistency
3. Preserve previous outputs, capture failure details, and retry with updated context
4. Permanently disable the Security Agent

**Correct answer:** Option 3

### Question 41/60
**Type:** true/false
**Instruction line:** Select the correct response:

The deck recommends limiting an agent to only the repositories required for its task as part of defining its execution scope.

Options:
1. True
2. False

**Correct answer:** Option 1 (True)

### Question 42/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Per the deck's "GitHub Governance Controls" table, which of the following are GitHub-native controls used to enforce agent governance? (Select all that apply)

Options:
1. Environments
2. Prompt instructions
3. Rulesets
4. CODEOWNERS

**Correct answer:** Options 1, 3 and 4

### Question 43/60
**Type:** single-select
**Instruction line:** Select the correct response:

Per the deck's best practice for planning, reasoning, and action, when should an agent be allowed to execute approved changes using tools?

Options:
1. Only after the action has already begun
2. Only after the plan has been validated
3. Continuously, in parallel with planning
4. As soon as reasoning is complete, without further validation

**Correct answer:** Option 2

### Question 44/60
**Type:** single-select
**Instruction line:** Select the correct response:

A team separates its agent's responsibilities into distinct Planning, Reasoning, and Action stages. According to the deck's recommended best practice for this separation, when should the Action stage be allowed to begin?

Options:
1. Continuously, running in parallel with Planning
2. Only after the plan has been validated
3. As soon as the Reasoning stage identifies a viable option
4. Only once the Evaluate stage of a prior task has finished

**Correct answer:** Option 2

**Repeat of 43/60** with reordered options. Mapped by option text.

### Question 45/60
**Type:** true/false
**Instruction line:** Select the correct response:

According to the deck's best practice for tuning agent behavior, agents should be tuned based on assumptions about likely failure modes rather than waiting for evidence from evaluation.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 46/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each governance mechanism (Column A) to its purpose as described in the deck (Column B).

Column A:
1. Least-privilege access
2. Protected branches
3. Audit logs
4. Human approval

Column B:
a. Prevent unauthorized changes
b. Applied to tools and resources to limit exposure
c. Monitor agent activity
d. Required for important decisions and high-risk operations

Options:
1. 1-a, 2-b, 3-c, 4-d
2. 1-b, 2-a, 3-c, 4-d
3. 1-b, 2-a, 3-d, 4-c
4. 1-a 2-c, 3-b, 4-b (sic)

**Correct answer:** Option 2
- Least-privilege access: Applied to tools and resources to limit exposure
- Protected branches: Prevent unauthorized changes
- Audit logs: Monitor agent activity
- Human approval: Required for important decisions and high-risk operations

**Flag:** Option 4 is rendered "1-a 2-c, 3-b, 4-b" (sic), with a missing comma and choice b used twice.

### Question 47/60
**Type:** single-select
**Instruction line:** Select the correct response:

A team wants a system that pursues a defined goal and can execute a multi-step workflow on its own, rather than one that simply responds to a single prompt and waits for the next instruction. Which type of system does this describe?

Options:
1. Orchestrator component
2. AI Assistant
3. AI Agent
4. Planning component

**Correct answer:** Option 3

### Question 48/60
**Case study:** CASE STUDY 2 – Contoso (see shared section)
**Type:** true/false
**Instruction line:** Select the correct response:

Per Contoso's business requirements, governance controls should evolve continuously alongside the agent system rather than being configured once during the initial rollout.

Options:
1. True
2. False

**Correct answer:** Option 1 (True)

### Question 49/60
**Type:** single-select
**Instruction line:** Select the correct response:

A team evaluates an agent purely by checking whether its final pull request was merged, without reviewing which tools it used, whether it followed organizational policy, or how efficiently it completed the workflow. Which of the deck's evaluation best practices does this violate?

Options:
1. Treat every agent as a separate identity
2. Prevent unsafe actions before execution rather than detecting them afterward
3. Evaluate both the final outcome and the execution process
4. Tune agents based on evidence, not assumptions

**Correct answer:** Option 3

### Question 50/60
**Type:** true/false
**Instruction line:** Select the correct response:

Per the deck's Architecture Best Practices, governance should be added only after an agent's architecture has been finalized and deployed.

Options:
1. True
2. False

**Correct answer:** Option 2 (False)

### Question 51/60
**Type:** single-select
**Instruction line:** Select the correct response:

An agent's response quality degrades over a long-running session as irrelevant retrieved information and outdated memories accumulate in its context window. Which best practice from the deck most directly addresses this problem?

Options:
1. Persist all agent state exclusively inside the model's context so nothing is ever lost
2. Retrieve only relevant context, remove stale information regularly, and summarize long conversations
3. Grant the agent broader tool permissions so it can re-fetch data as needed
4. Combine all specialized agents into a single agent to simplify context management

**Correct answer:** Option 2

### Question 52/60
**Type:** single-select
**Instruction line:** Select the correct response:

In the Agent Lifecycle (Plan → Act → Evaluate), what happens specifically during the **Act** stage?

Options:
1. The agent verifies results against the defined success criteria.
2. The agent executes approved tasks using the appropriate tools.
3. The agent defines the tasks required to achieve the objective.
4. The agent captures approval decisions as reviewable artifacts.

**Correct answer:** Option 2

### Question 53/60
**Type:** single-select
**Instruction line:** Select the correct response:

Two agents in a workflow submit conflicting recommendations, and automated validation is unable to determine which one is correct. Per the deck's guidance on detecting and resolving conflicts, what should happen next?

Options:
1. Disable branch protection so either agent can overwrite the other
2. Escalate the unresolved conflict to a human for review
3. Merge both recommendations automatically to save time
4. Re-run both agents simultaneously until they agree

**Correct answer:** Option 2

### Question 54/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Which of the following does the deck identify as a common governance pitfall? (Select all that apply)

Options:
1. Reviewing permissions regularly
2. Ignoring audit logs and workflow history
3. Treating governance as a one-time activity
4. Granting agents excessive permissions

**Correct answer:** Options 2, 3 and 4

### Question 55/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Per the deck's "Common Agent Responsibilities," which of the following are listed as responsibilities an agent may perform? (Select all that apply)

Options:
1. Create issues, pull requests, and documentation updates
2. Analyze repositories and understand project context
3. Set organization-wide compliance policy without any review
4. Execute workflows, tests, and validation processes

**Correct answer:** Options 1, 2 and 4

### Question 56/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each agent failure type (Column A) to its example, per the deck's Common Root Causes table (Column B).

Column A:
1. Reasoning error
2. Tool misuse
3. Context issue
4. Environment issue

Column B:
a. Missing or outdated information
b. Wrong API or command selected
c. Permission or configuration failure
d. Incorrect implementation approach

Options:
1. 1-d, 2-c, 3-a, 4-b
2. 1-d, 2-a, 3-b, 4-c
3. 1-d, 2-b, 3-c, 4-a
4. 1-d, 2-b, 3-a, 4-c

**Correct answer:** Option 4
- Reasoning error: Incorrect implementation approach
- Tool misuse: Wrong API or command selected
- Context issue: Missing or outdated information
- Environment issue: Permission or configuration failure

**Repeat of 1/60** with relettered Column B. Mapped by choice text.

### Question 57/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Which of the following are identified in the deck as agent architecture anti-patterns? (Select all that apply)

Options:
1. Designing agents without measurable outcomes
2. Assigning clear responsibilities to each agent
3. Creating one agent responsible for every task
4. Combining planning and execution without controls

**Correct answer:** Options 1, 3 and 4

### Question 58/60
**Type:** multi-select
**Instruction line:** Select the correct response(s): (Select all that apply)

Per the deck's "Blocking Unsafe Actions" guidance, which of the following should agents be prevented from doing? (Select all that apply)

Options:
1. Bypassing required reviews
2. Accessing unauthorized resources
3. Using automated checks before human approval
4. Performing irreversible actions without approval

**Correct answer:** Options 1, 2 and 4

### Question 59/60
**Type:** matching
**Instruction line:** Select the correct response:

Match each GitHub element (Column A) to its role in making GitHub the system of record and control plane for agent activity, per the deck (Column B).

Column A:
1. Repositories
2. Pull Requests
3. GitHub Actions
4. Audit history

Column B:
a. Enable collaboration between agents and developers
b. Provide the source of truth for code and documentation
c. Provides visibility into every agent action
d. Automate validation and deployment activities

Options:
1. 1-d, 2-b, 3-c, 4-a
2. 1-a, 2-b, 3-c, 4-d
3. 1-c, 2-a, 3-b, 4-d
4. 1-b, 2-a, 3-d, 4-c

**Correct answer:** Option 4
- Repositories: Provide the source of truth for code and documentation
- Pull Requests: Enable collaboration between agents and developers
- GitHub Actions: Automate validation and deployment activities
- Audit history: Provides visibility into every agent action

### Question 60/60
**Type:** single-select
**Instruction line:** Select the correct response:

A team requires manual human approval for every single agent action — including low-risk, repetitive, read-only operations — which significantly slows delivery. Which best practice from the deck does this design violate?

Options:
1. Governance evolves alongside the agent system
2. Human review should reduce risk, not become a bottleneck
3. Treat every agent as a separate identity
4. Analyze why an agent failed before changing the workflow

**Correct answer:** Option 2
