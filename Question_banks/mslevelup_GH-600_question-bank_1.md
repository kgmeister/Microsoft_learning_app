# GH-600 Question Bank (MS Level Up)

Source: 60-question assessment, screenshots transcribed verbatim.

## Conventions

- Each question is worth 1 Point.
- **Type** is read from the portal's own instruction line:
  - `single` = "Select the correct response:" (one answer)
  - `multi` = "Select the correct response(s):" (checkboxes, "Select all that apply" in the stem)
- Options are listed in the order the portal displayed them. The portal gave options no letter labels, so none are added here.
- Matching questions are single-select. Each option is a pairing string such as `1-b, 2-a, 3-c`.
- Stems, options and case-study text are transcribed exactly as shown, including the portal's own typos and oddities. Items worth noting are marked `(sic)`.
- Quotation marks and apostrophes are normalized to straight characters. Em dashes and arrows (→) inside case-study text are kept as shown.
- Case-study questions point to a shared case study in the **Case Studies** section. The question's own text is in its Stem field.
- Correct answers: confirmed correct by the portal for Q1 to Q60, except Q33, which the portal marked incorrect. Q33 records the portal's stated correct answer.

## Case Study Verification

The case-study text was compared across every question that uses it, by OCR and a letter-by-letter diff.

- CASE STUDY 1 (ZAVA) appears in Q27, Q36, Q37, Q41, Q53, Q58. The body text is identical in all six.
- CASE STUDY 2 (Contoso) appears in Q5, Q10, Q30, Q44, Q51, Q59. The body text is identical in all six.
- Only the final paragraph, which holds the question itself, differs between questions. That paragraph is the Stem below.

## Case Studies

### CASE STUDY 1 – ZAVA (used by Q27, Q36, Q37, Q41, Q53, Q58)

```
CASE STUDY 1 – ZAVA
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
```

### CASE STUDY 2 – Contoso (used by Q5, Q10, Q30, Q44, Q51, Q59)

```
CASE STUDY 2 – Contoso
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
```

---

## Questions

## Q1
- Type: single
- Stem: In the deck's Multi-Agent Recovery example, a Security Agent fails mid-workflow. Which of the following actions is NOT part of the deck's recommended recovery sequence for this scenario?
- Options:
  - Capture failure details
  - Retry with updated context, escalating if validation cannot complete
  - Preserve previous outputs
  - Restart the entire workflow from the beginning
- Correct answer: Restart the entire workflow from the beginning

## Q2
- Type: single (True/False)
- Stem: The deck's best practice for plan validation recommends executing an agent's plan immediately after it is generated, before any review, in order to save time.
- Options:
  - True
  - False
- Correct answer: False

## Q3
- Type: single (True/False)
- Stem: Per the deck, governance should be treated as a one-time setup activity completed before an agent's initial deployment.
- Options:
  - True
  - False
- Correct answer: False

## Q4
- Type: single
- Stem: In the Agent Lifecycle (Plan → Act → Evaluate), what happens specifically during the **Act** stage?
- Options:
  - The agent captures approval decisions as reviewable artifacts.
  - The agent verifies results against the defined success criteria.
  - The agent defines the tasks required to achieve the objective.
  - The agent executes approved tasks using the appropriate tools.
- Correct answer: The agent executes approved tasks using the appropriate tools.
- Note: the stem shows literal asterisks around "Act" (unrendered markdown in the portal).

## Q5
- Type: single (True/False)
- Case study: CASE STUDY 2 – Contoso (see Case Studies)
- Stem: Per Contoso's business requirements, governance controls should evolve continuously alongside the agent system rather than being configured once during the initial rollout.
- Options:
  - True
  - False
- Correct answer: True

## Q6
- Type: single
- Stem: An agent's response quality degrades over a long-running session as irrelevant retrieved information and outdated memories accumulate in its context window. Which best practice from the deck most directly addresses this problem?
- Options:
  - Retrieve only relevant context, remove stale information regularly, and summarize long conversations
  - Persist all agent state exclusively inside the model's context so nothing is ever lost
  - Combine all specialized agents into a single agent to simplify context management
  - Grant the agent broader tool permissions so it can re-fetch data as needed
- Correct answer: Retrieve only relevant context, remove stale information regularly, and summarize long conversations

## Q7
- Type: single (True/False)
- Stem: The deck states that multi-agent architectures should avoid assigning clear responsibilities to individual agents so that the system remains flexible.
- Options:
  - True
  - False
- Correct answer: False

## Q8
- Type: multi
- Stem: Per the deck's "Architecture Best Practices," which of the following are recommended when designing agent architecture? (Select all that apply)
- Options:
  - Delay governance until after the architecture is finalized and deployed
  - Prefer modular components over monolithic designs
  - Design integrations around well-defined interfaces
  - Continuously evaluate and improve agent performance
- Correct answers:
  - Prefer modular components over monolithic designs
  - Design integrations around well-defined interfaces
  - Continuously evaluate and improve agent performance

## Q9
- Type: single (True/False)
- Stem: According to the deck's best practice for tuning agent behavior, agents should be tuned based on assumptions about likely failure modes rather than waiting for evidence from evaluation.
- Options:
  - True
  - False
- Correct answer: False

## Q10
- Type: single
- Case study: CASE STUDY 2 – Contoso (see Case Studies)
- Stem: Two of Contoso's agents submit pull requests that repeatedly conflict because they change the same files, and automated validation cannot determine which change is correct. Per Contoso's technical requirements, what should happen next?
- Options:
  - Disable branch protection so either agent's change can overwrite the other
  - Re-run both agents simultaneously until they happen to agree
  - Escalate the unresolved conflict to a human reviewer
  - Automatically merge whichever pull request passed its checks first
- Correct answer: Escalate the unresolved conflict to a human reviewer

## Q11
- Type: multi
- Stem: Which of the following does the deck identify as a common governance pitfall? (Select all that apply)
- Options:
  - Ignoring audit logs and workflow history
  - Reviewing permissions regularly
  - Granting agents excessive permissions
  - Treating governance as a one-time activity
- Correct answers:
  - Ignoring audit logs and workflow history
  - Granting agents excessive permissions
  - Treating governance as a one-time activity

## Q12
- Type: single
- Stem: A team separates its agent's responsibilities into distinct Planning, Reasoning, and Action stages. According to the deck's recommended best practice for this separation, when should the Action stage be allowed to begin?
- Options:
  - Continuously, running in parallel with Planning
  - As soon as the Reasoning stage identifies a viable option
  - Only after the plan has been validated
  - Only once the Evaluate stage of a prior task has finished
- Correct answer: Only after the plan has been validated

## Q13
- Type: single (True/False)
- Stem: Per the deck's Architecture Best Practices, governance should be added only after an agent's architecture has been finalized and deployed.
- Options:
  - True
  - False
- Correct answer: False

## Q14
- Type: single
- Stem: Per the deck's guidance on defining agent objectives, what should be established before an agent is allowed to begin autonomous execution?
- Options:
  - The agent's underlying model version
  - The size of the target repository
  - Measurable outcomes
  - The number of tools the agent has access to
- Correct answer: Measurable outcomes

## Q15
- Type: multi
- Stem: Per the deck's "GitHub Governance Controls" table, which of the following are GitHub-native controls used to enforce agent governance? (Select all that apply)
- Options:
  - CODEOWNERS
  - Rulesets
  - Environments
  - Prompt instructions
- Correct answers:
  - CODEOWNERS
  - Rulesets
  - Environments

## Q16
- Type: single (matching)
- Stem: Match each GitHub element (Column A) to its role in making GitHub the system of record and control plane for agent activity, per the deck (Column B).
  - Column A:
    - 1. Repositories
    - 2. Pull Requests
    - 3. GitHub Actions
    - 4. Audit history
  - Column B:
    - a. Enable collaboration between agents and developers
    - b. Provide the source of truth for code and documentation
    - c. Provides visibility into every agent action
    - d. Automate validation and deployment activities
- Options:
  - 1-c, 2-a, 3-b, 4-d
  - 1-a, 2-b, 3-c, 4-d
  - 1-b, 2-a, 3-d, 4-c
  - 1-d, 2-b, 3-c, 4-a
- Correct answer: 1-b, 2-a, 3-d, 4-c

## Q17
- Type: single (True/False)
- Stem: Per the deck's Human-in-the-Loop guidance, accountability for agent actions remains with people, not with the AI agents themselves.
- Options:
  - True
  - False
- Correct answer: True

## Q18
- Type: multi
- Stem: Which of the following does the deck identify as a risk of Agentic AI? (Select all that apply)
- Options:
  - Improper permissions can expose sensitive resources
  - Agents may produce incorrect or incomplete solutions
  - Agents remove the need for organizational governance controls
  - External tools may introduce security or compliance risks
- Correct answers:
  - Improper permissions can expose sensitive resources
  - Agents may produce incorrect or incomplete solutions
  - External tools may introduce security or compliance risks

## Q19
- Type: single
- Stem: A team requires manual human approval for every single agent action — including low-risk, repetitive, read-only operations — which significantly slows delivery. Which best practice from the deck does this design violate?
- Options:
  - Human review should reduce risk, not become a bottleneck
  - Analyze why an agent failed before changing the workflow
  - Governance evolves alongside the agent system
  - Treat every agent as a separate identity
- Correct answer: Human review should reduce risk, not become a bottleneck

## Q20
- Type: single
- Stem: A team evaluates an agent purely by checking whether its final pull request was merged, without reviewing which tools it used, whether it followed organizational policy, or how efficiently it completed the workflow. Which of the deck's evaluation best practices does this violate?
- Options:
  - Prevent unsafe actions before execution rather than detecting them afterward
  - Treat every agent as a separate identity
  - Evaluate both the final outcome and the execution process
  - Tune agents based on evidence, not assumptions
- Correct answer: Evaluate both the final outcome and the execution process

## Q21
- Type: single (True/False)
- Stem: Statement: According to the deck, accountability for agent-generated work remains with people, not with AI agents.
- Options:
  - True
  - False
- Correct answer: True

## Q22
- Type: multi
- Stem: A team is reviewing how GitHub functions as the system of record and control plane for agentic development. Which capabilities does the deck attribute to GitHub in this role? (Select all that apply)
- Options:
  - GitHub removes the need for human reviewers on agent-generated pull requests
  - Repositories provide the source of truth for code and documentation
  - Audit history provides visibility into every agent action
  - GitHub Actions automate validation and deployment activities
- Correct answers:
  - Repositories provide the source of truth for code and documentation
  - Audit history provides visibility into every agent action
  - GitHub Actions automate validation and deployment activities

## Q23
- Type: multi
- Stem: Which of the following are listed in the deck as characteristics of Agentic AI? (Select all that apply)
- Options:
  - Breaks complex goals into smaller, manageable tasks
  - Selects the appropriate tools for each step
  - Requires continuous user input for every action
  - Adapts when conditions or requirements change
- Correct answers:
  - Breaks complex goals into smaller, manageable tasks
  - Selects the appropriate tools for each step
  - Adapts when conditions or requirements change

## Q24
- Type: multi
- Stem: Per the deck's "Risks of Agentic AI" and "Common Agent Design Mistakes," which of the following does the deck warn against? (Select all that apply)
- Options:
  - Automating high-risk actions without approval
  - Improper permissions that can expose sensitive resources
  - Reviewing a proposed plan before execution begins
  - Combining planning and execution into a single step
- Correct answers:
  - Automating high-risk actions without approval
  - Improper permissions that can expose sensitive resources
  - Combining planning and execution into a single step

## Q25
- Type: single (matching)
- Stem: Match each agent failure type (Column A) to its example, per the deck's Common Root Causes table (Column B).
  - Column A:
    - 1. Reasoning error
    - 2. Tool misuse
    - 3. Context issue
    - 4. Environment issue
  - Column B:
    - a. Missing or outdated information
    - b. Wrong API or command selected
    - c. Permission or configuration failure
    - d. Incorrect implementation approach
- Options:
  - 1-d, 2-a, 3-b, 4-c
  - 1-d, 2-b, 3-c, 4-a
  - 1-d, 2-b, 3-a, 4-c
  - 1-d, 2-c, 3-a, 4-b
- Correct answer: 1-d, 2-b, 3-a, 4-c

## Q26
- Type: multi
- Stem: Per the deck's "Common Agent Responsibilities," which of the following are listed as responsibilities an agent may perform? (Select all that apply)
- Options:
  - Execute workflows, tests, and validation processes
  - Set organization-wide compliance policy without any review
  - Create issues, pull requests, and documentation updates
  - Analyze repositories and understand project context
- Correct answers:
  - Execute workflows, tests, and validation processes
  - Create issues, pull requests, and documentation updates
  - Analyze repositories and understand project context

## Q27
- Type: single (True/False)
- Case study: CASE STUDY 1 – ZAVA (see Case Studies)
- Stem: Per ZAVA's security requirements, the pilot agent should be granted broad repository permissions upfront so that future tasks won't require reconfiguration.
- Options:
  - True
  - False
- Correct answer: False

## Q28
- Type: multi
- Stem: A reviewer is auditing a multi-agent design for common mistakes. Which of the following does the deck identify as a common design pitfall? (Select all that apply)
- Options:
  - Sharing excessive permissions across agents
  - Isolating each agent's execution using dedicated branches
  - Running agents without observability
  - Building one "super agent" instead of specialists
- Correct answers:
  - Sharing excessive permissions across agents
  - Running agents without observability
  - Building one "super agent" instead of specialists

## Q29
- Type: single
- Stem: Per the deck's best practice for planning, reasoning, and action, when should an agent be allowed to execute approved changes using tools?
- Options:
  - Only after the plan has been validated
  - Only after the action has already begun
  - Continuously, in parallel with planning
  - As soon as reasoning is complete, without further validation
- Correct answer: Only after the plan has been validated

## Q30
- Type: single (matching)
- Case study: CASE STUDY 2 – Contoso (see Case Studies)
- Stem: As part of its evaluation redesign, Contoso is classifying agent failures using its failure-analysis approach. Match each failure type (Column A) to its example (Column B).
  - Column A:
    - 1. Reasoning error
    - 2. Tool misuse
    - 3. Context issue
    - 4. Environment issue
  - Column B:
    - a. Wrong API or command selected
    - b. Missing or outdated information
    - c. Incorrect implementation approach
    - d. Permission or configuration failure
- Options:
  - 1-c, 2-a, 3-b, 4-d
  - 1-b, 2-d, 3-c, 4-a
  - 1-d, 2-b, 3-c, 4-a
  - 1-a, 2-b, 3-c, 4-d
- Correct answer: 1-c, 2-a, 3-b, 4-d
- Note: the question number was not visible on this screenshot. Q30 is assigned by sequence (it follows Q29 and precedes Q31).

## Q31
- Type: single
- Stem: Two agents in a workflow submit conflicting recommendations, and automated validation is unable to determine which one is correct. Per the deck's guidance on detecting and resolving conflicts, what should happen next?
- Options:
  - Re-run both agents simultaneously until they agree
  - Escalate the unresolved conflict to a human for review
  - Disable branch protection so either agent can overwrite the other
  - Merge both recommendations automatically to save time
- Correct answer: Escalate the unresolved conflict to a human for review

## Q32
- Type: single (matching)
- Stem: Match each stage (Column A) to its purpose, per the deck's "Planning, Reasoning, and Action" table (Column B).
  - Column A:
    - 1. Planning
    - 2. Reasoning
    - 3. Action
  - Column B:
    - a. Analyze options and make decisions
    - b. Define the tasks and execution strategy
    - c. Execute approved changes using tools
- Options:
  - 1-a, 2-b, 3-c
  - 1-a, 2-c, 3-b
  - 1-a, 2-c, 3-b
  - 1-b, 2-a, 3-c
- Correct answer: 1-b, 2-a, 3-c
- Note (sic): the second and third options are identical in the portal.

## Q33
- Type: multi (checkbox format as displayed)
- Stem: Match each agent architecture component (Column A) to its function (Column B).
- Options (question page order):
  - Maintains context
  - Breaks goals into tasks
  - Generates reasoning and decisions
  - Coordinates the workflow
  - Executes external actions
- Correct answer (as stated by the portal's results screen): Coordinates the workflow
- Result screen (verbatim):
  - "Question 33"
  - "Match each agent architecture component (Column A) to its function (Column B)."
  - "Choices: - Coordinates the workflow - Generates reasoning and decisions - Maintains context - Breaks goals into tasks - Executes external actions"
  - "Response: Coordinates the workflow"
  - "Response: Generates reasoning and decisions"
  - "Response: Maintains context"
  - "Response: Breaks goals into tasks"
  - "Response: Executes external actions"
  - "Correct answer: Coordinates the workflow"
  - "Score: 0 out of 1"
- Note: this question appears malformed in the portal. It says "Match each ... component (Column A) to its function (Column B)", but no Column A is displayed and the answer area is checkboxes. Submitting all five choices scored 0 out of 1, and the portal reports a single correct answer.

## Q34
- Type: single
- Stem: A team wants a system that pursues a defined goal and can execute a multi-step workflow on its own, rather than one that simply responds to a single prompt and waits for the next instruction. Which type of system does this describe?
- Options:
  - AI Agent
  - Planning component
  - AI Assistant
  - Orchestrator component
- Correct answer: AI Agent

## Q35
- Type: multi
- Stem: A team is deciding what to persist so a multi-agent workflow can survive a restart without losing progress. Per the deck's "Capturing Agent State as Artifacts" guidance, which of the following should durable state capture? (Select all that apply)
- Options:
  - Completed tasks and decisions
  - Tool execution history
  - Validation outcomes
  - A complete, permanent transcript of every prior conversation
- Correct answers:
  - Completed tasks and decisions
  - Tool execution history
  - Validation outcomes

## Q36
- Type: single
- Case study: CASE STUDY 1 – ZAVA (see Case Studies)
- Stem: ZAVA's pilot agent needs to query an internal enterprise system (not a public repository or a production service) as part of a workflow step. Per ZAVA's technical requirements, which execution environment should this specific task use?
- Options:
  - GitHub Actions
  - A protected environment
  - Self-hosted infrastructure
  - Whichever environment is fastest to configure
- Correct answer: Self-hosted infrastructure

## Q37
- Type: single (matching)
- Case study: CASE STUDY 1 – ZAVA (see Case Studies)
- Stem: ZAVA is implementing tool access through MCP. Match each MCP role (Column A) to its function in ZAVA's design (Column B).
  - Column A:
    - 1. MCP Client
    - 2. MCP Server
    - 3. Agent
  - Column B:
    - a. Selects and invokes the tools needed for the current task
    - b. Requests the tools that are available
    - c. Exposes the tools and resources the agent can use
- Options:
  - 1-a, 2-c, 3-b
  - 1-c, 2-b, 3-a
  - 1-b, 2-a, 3-c
  - 1-b, 2-c, 3-a
- Correct answer: 1-b, 2-c, 3-a

## Q38
- Type: single
- Stem: An agent produces a logically sound plan and has the correct tools available, but at execution time it invokes the wrong API endpoint to complete the task. Per the deck's "Common Root Causes" table for agent failure analysis, which failure type does this best represent?
- Options:
  - Context issue
  - Tool misuse
  - Reasoning error
  - Environment issue
- Correct answer: Tool misuse

## Q39
- Type: single (matching)
- Stem: Match each evaluation metric (Column A) to what it measures, per the deck's "Designing Evaluation Signals" table (Column B).
  - Column A:
    - 1. Task Success
    - 2. Accuracy
    - 3. Tool Usage
    - 4. Efficiency
    - 5. Policy Compliance
  - Column B:
    - a. Correctness of results
    - b. Appropriate tool selection
    - c. Goal completion
    - d. Adherence to organizational rules
    - e. Time and resource consumption
- Options:
  - 1-d, 2-b, 3-a, 4-c, 5-e
  - 1-b, 2-e, 3-d, 4-a, 5-c
  - 1-a, 2-e, 3-d, 4-b, 5-c
  - 1-c, 2-a, 3-b, 4-e, 5-d
- Correct answer: 1-c, 2-a, 3-b, 4-e, 5-d

## Q40
- Type: single (matching)
- Stem: Match each stage of the Agent Lifecycle (Column A) to what it does (Column B).
  - Column A:
    - 1. Plan
    - 2. Act
    - 3. Evaluate
  - Column B:
    - a. Executes approved tasks using the appropriate tools
    - b. Defines the tasks required to achieve the objective
    - c. Verifies results against the defined success criteria
- Options:
  - 1-b, 2-a, 3-c
  - 1-c, 2-v, 3-a
  - 1-a, 2-b, 3-c
- Correct answer: 1-b, 2-a, 3-c
- Note (sic): the second option reads "2-v" in the portal. This question has three options, not four.

## Q41
- Type: single (True/False)
- Case study: CASE STUDY 1 – ZAVA (see Case Studies)
- Stem: Per ZAVA's technical requirements, a task that automates repository actions such as creating a branch or opening a pull request should run in GitHub Actions.
- Options:
  - True
  - False
- Correct answer: True

## Q42
- Type: single (matching)
- Stem: Match each governance mechanism (Column A) to its purpose as described in the deck (Column B).
  - Column A:
    - 1. Least-privilege access
    - 2. Protected branches
    - 3. Audit logs
    - 4. Human approval
  - Column B:
    - a. Prevent unauthorized changes
    - b. Applied to tools and resources to limit exposure
    - c. Monitor agent activity
    - d. Required for important decisions and high-risk operations
- Options:
  - 1-b, 2-a, 3-d, 4-c
  - 1-a, 2-b, 3-c, 4-d
  - 1-b, 2-a, 3-c, 4-d
  - 1-a 2-c, 3-b, 4-b
- Correct answer: 1-b, 2-a, 3-c, 4-d
- Note (sic): the fourth option is missing a comma after "1-a" in the portal.

## Q43
- Type: single (True/False)
- Stem: Per the deck, combining planning and execution into a single step is a recommended way to improve an agent's efficiency.
- Options:
  - True
  - False
- Correct answer: False

## Q44
- Type: single
- Case study: CASE STUDY 2 – Contoso (see Case Studies)
- Stem: Contoso's Security Agent fails mid-workflow, and the on-call engineer's instinct is to restart the entire pipeline from the beginning. Per Contoso's technical requirements, what should the recovery process do instead?
- Options:
  - Preserve previous outputs, capture failure details, and retry with updated context
  - Restart the entire workflow from the beginning to guarantee consistency
  - Permanently disable the Security Agent
  - Skip the Security Agent's task and continue with the next agent
- Correct answer: Preserve previous outputs, capture failure details, and retry with updated context

## Q45
- Type: multi
- Stem: Per the deck's "Human-in-the-Loop" guidance, which of the following are stated as part of keeping humans involved in agent workflows? (Select all that apply)
- Options:
  - Humans define objectives and approve important decisions
  - Protected branches prevent unauthorized changes
  - Accountability shifts to the AI agent once it is deployed
  - Reviews ensure code quality and security before deployment
- Correct answers:
  - Humans define objectives and approve important decisions
  - Protected branches prevent unauthorized changes
  - Reviews ensure code quality and security before deployment

## Q46
- Type: multi
- Stem: Per the deck's "Blocking Unsafe Actions" guidance, which of the following should agents be prevented from doing? (Select all that apply)
- Options:
  - Accessing unauthorized resources
  - Bypassing required reviews
  - Performing irreversible actions without approval
  - Using automated checks before human approval
- Correct answers:
  - Accessing unauthorized resources
  - Bypassing required reviews
  - Performing irreversible actions without approval

## Q47
- Type: single
- Stem: An agent is midway through a multi-step task. Per the deck's "Characteristics of Agentic AI," what does it do immediately after completing a step and before moving to the next one?
- Options:
  - Adapts its plan without reviewing the result
  - Evaluates the outcome of that step
  - Restarts the entire task from the beginning
  - Escalates automatically to a human reviewer
- Correct answer: Evaluates the outcome of that step

## Q48
- Type: multi
- Stem: A Planner Agent is handing off an implementation plan to a Developer Agent. Which of the following are listed in the deck as requirements for an effective agent handoff? (Select all that apply)
- Options:
  - Allow agents to exchange informal, free-text messages instead of structured data
  - Validate outputs before passing work forward
  - Preserve decisions and intermediate results
  - Define clear inputs and outputs between agents
- Correct answers:
  - Validate outputs before passing work forward
  - Preserve decisions and intermediate results
  - Define clear inputs and outputs between agents

## Q49
- Type: single
- Stem: A team is separating an agent's responsibilities into distinct stages, per the deck's "Planning, Reasoning, and Action" model. Which stage is responsible for analyzing options and making decisions?
- Options:
  - Action
  - Planning
  - Reasoning
  - Evaluation
- Correct answer: Reasoning

## Q50
- Type: single (True/False)
- Stem: The deck recommends limiting an agent to only the repositories required for its task as part of defining its execution scope.
- Options:
  - True
  - False
- Correct answer: True

## Q51
- Type: single (True/False)
- Case study: CASE STUDY 2 – Contoso (see Case Studies)
- Stem: Per Contoso's technical requirements, agents should retain a complete, permanent transcript of every conversation so that maximum context is always available for future tasks.
- Options:
  - True
  - False
- Correct answer: False

## Q52
- Type: single (True/False)
- Stem: The deck recommends preventing unsafe agent actions before execution through technical controls, rather than relying solely on detecting violations after they occur.
- Options:
  - True
  - False
- Correct answer: True

## Q53
- Type: single
- Case study: CASE STUDY 1 – ZAVA (see Case Studies)
- Stem: ZAVA's earlier proof-of-concept let the pilot agent execute changes immediately after planning, with no review step in between. Which practice from ZAVA's technical requirements most directly corrects this specific gap?
- Options:
  - Registering additional MCP servers for the agent to use
  - Granting the agent read-only access to every repository
  - Running the agent exclusively inside a protected environment
  - Requiring the agent to produce a reviewable plan and obtaining approval before any action is taken
- Correct answer: Requiring the agent to produce a reviewable plan and obtaining approval before any action is taken

## Q54
- Type: multi
- Stem: Which of the following are identified in the deck as agent architecture anti-patterns? (Select all that apply)
- Options:
  - Designing agents without measurable outcomes
  - Creating one agent responsible for every task
  - Assigning clear responsibilities to each agent
  - Combining planning and execution without controls
- Correct answers:
  - Designing agents without measurable outcomes
  - Creating one agent responsible for every task
  - Combining planning and execution without controls

## Q55
- Type: single (matching)
- Stem: Match each element every agent should define (Column A) to its description, per the deck's "Defining Agent Objectives" (Column B).
  - Column A:
    - 1. Required inputs
    - 2. Expected outputs
    - 3. Success criteria
  - Column B:
    - a. How completion of the task is measured
    - b. What must be provided before execution starts
    - c. The artifacts the agent is expected to generate
- Options:
  - 1-c, 2-a, 3-c
  - 1-b, 2-c, 3-a
  - 1-c, 2-b, 3-a
  - 1-a, 2-b, 3-c
- Correct answer: 1-b, 2-c, 3-a
- Note (sic): the first option assigns "c" twice in the portal.

## Q56
- Type: single
- Stem: An agent must carry information forward across multiple steps of a long-running workflow so that earlier decisions and context are not lost. Which building block of an agent's architecture is directly responsible for this?
- Options:
  - Tools
  - Orchestrator
  - Model
  - Memory
- Correct answer: Memory

## Q57
- Type: single (True/False)
- Stem: Per the deck, GitHub Actions automate validation and deployment activities as part of GitHub's role as the system of record and control plane.
- Options:
  - True
  - False
- Correct answer: True

## Q58
- Type: multi
- Case study: CASE STUDY 1 – ZAVA (see Case Studies)
- Stem: Per ZAVA's security requirements, which of the following controls must be in place before an agent-authored change can reach production? (Select all that apply)
- Options:
  - Environment approval before the change reaches production
  - Pull request review and branch protection before merge
  - Unrestricted write access for the agent to simplify implementation
  - Audit logging of the agent's actions
- Correct answers:
  - Environment approval before the change reaches production
  - Pull request review and branch protection before merge
  - Audit logging of the agent's actions

## Q59
- Type: multi
- Case study: CASE STUDY 2 – Contoso (see Case Studies)
- Stem: Contoso's governance review identified practices that need to be corrected. Based on the case study's challenges and security requirements, which of the following are practices Contoso needs to move away from? (Select all that apply)
- Options:
  - Treating governance as a one-time activity instead of an ongoing lifecycle
  - Relying only on prompt instructions instead of enforced technical controls
  - Escalating unresolved pull request conflicts to human reviewers
  - Reviewing agent permissions regularly
- Correct answers:
  - Treating governance as a one-time activity instead of an ongoing lifecycle
  - Relying only on prompt instructions instead of enforced technical controls

## Q60
- Type: single (matching)
- Stem: Match each GitHub-native governance control (Column A) to its purpose (Column B).
  - Column A:
    - 1. Rulesets
    - 2. Branch Protection
    - 3. CODEOWNERS
    - 4. Required Checks
    - 5. Environments
  - Column B:
    - a. Protect deployments with approvals
    - b. Enforce repository policies
    - c. Protect critical branches
    - d. Require designated reviewers
    - e. Validate changes before merging
- Options:
  - 1-a, 2-d, 3-b, 4-c, 5-e
  - 1-c, 2-a, 3-d, 4-e, 5-b
  - 1-d, 2-c, 3-e, 4-b, 5-a
  - 1-a, 2-b, 3-c, 4-d, 5-e
  - 1-b, 2-c, 3-d, 4-e, 5-a
- Correct answer: 1-b, 2-c, 3-d, 4-e, 5-a
- Note: this question has five options.
