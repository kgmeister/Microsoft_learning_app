# MS Level Up AB-100 Question Bank

## Header

**Repeat pairs:** none. These pairs test the same principle but are separate questions: 04/60 and 25/60; 07/60 and 53/60; 10/60 and 40/60; 23/60 and 28/60.

**Answer source:** none of the 60 answers is verified against a portal key. All are my own.

**Flagged items:**
- 20/60: channel discussions come from Teams messages, which Microsoft Graph serves. Option 3 still fails on "cross-tenant".
- 27/60: the Foundry model router product selects models automatically by prompt, with routing modes rather than authored static rules.
- 50/60: least certain. The statement names no Copilot for Sales context, and general Power Platform allows custom connectors in the default environment. The answer follows the Copilot for Sales restriction.

**Portal notes:**
- 19/60 and 54/60: the screenshots do not show the question number. Both numbers are inferred from the sequence.
- 54/60: the answer count is not stated.

**Shared case-study section:** Contoso HealthServices Group (CHG), used by 08/60, 18/60, 19/60, 22/60, 46/60, 52/60 and 54/60.

**Numbering:** options, items and choices are numbered by on-screen order. For choices laid out in several rows, the order is left to right, then top to bottom.

---

## Shared case study: CHG

The screenshot for 19/60 starts at "Data Quality". Its visible text matches this section from that line onward.

Customer Background

Contoso HealthServices Group (CHG) is a mid-sized US healthcare services organization operating across 12 states with approximately 8,500 employees spanning administrative, clinical support, and field operations. CHG manages patient intake, claims processing, HR onboarding, and field service coordination. The organization runs on a Microsoft 365 E5 license stack and uses Dynamics 365 Customer Service for patient case management.

Technology Background

| Component | Detail |
|---|---|
| Productivity | Microsoft 365 E5 (Teams, SharePoint, Outlook) |
| CRM / Operations | Dynamics 365 Customer Service + Field Service |
| Data Platform | Azure Data Lake (basic), Power Automate |
| AI Maturity | Early-stage — No AI CoE(Center of Excellence), no prompt library |
| Data Quality | HR and claims data siloed in 3 legacy systems with inconsistent schemas |
| Compliance | Patient data subject to HIPAA |

Key Challenges

Challenge 1 — Data Fragmentation & Compliance: Patient and claims data is fragmented across 3 legacy systems with no unified index. HIPAA mandates strict data residency, access controls, and audit logging for any AI workload touching patient records.

Challenge 2 — Governance Gap: When a CoE is missing or inadequate, shadow AI and under-governance become critical risks — overcentralization leads to bottlenecks, while undergovernance leads to ungoverned AI adoption.1 CHG has no AI CoE, no agent governance charter, and no responsible AI policy. Business teams are already deploying agents in Copilot Studio without architecture review.

Challenge 3 — ROI Uncertainty & Adoption Risk: The CTO wants 4 AI agent use cases live within 90 days. However, CHG has conducted no use case prioritization exercise, has no executive sponsor, and IT is concerned about low user adoption due to the absence of change management planning

**Typo (sic):** "CoE(Center", "adoption.1", no period after "change management planning"

---

## Question 01/60

**Type:** single-select
**Instruction:** Select the correct response:

A retail organization wants to build an autonomous agent in Copilot Studio to automatically process customer refund requests. The agent should access order records, calculate refund eligibility, and execute refund transactions in the ERP system — all without human approval.6

What is the MOST critical architectural risk the solution architect must address before deploying this agent?

1. The agent has unrestricted action permissions that violate the principle of least privilege
2. The agent lacks sufficient trigger configuration for scheduled events
3. The agent may not support enough knowledge sources to ground responses
4. The agent cannot be published to Microsoft Teams without admin approval

**Correct answer:** option 1
**Typo (sic):** "approval.6"

---

## Question 02/60

**Type:** single-select
**Instruction:** Select the correct response:

An insurance company is preparing to launch an AI agent for claims triage. During a structured Responsible AI review, the fairness assessment reveals that the agent generates statistically different outcomes for similar claim profiles submitted by customers from different demographic groups. The product owner wants to launch on the scheduled date and address the bias issue in a post-launch patch.

What should the architect recommend?

1. Launch on schedule but add a disclaimer that the agent's recommendations are AI-generated and subject to change
2. Replace the AI agent with a manual rules-based triage system to eliminate bias risk entirely
3. Delay the launch until the fairness issue is identified, root-caused, and mitigated — Fairness is a core Responsible AI principle that must be satisfied before deployment
4. Launch to a limited pilot group and use production telemetry to quantify the bias before patching

**Correct answer:** option 3

---

## Question 03/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: A large enterprise has 12 AI use case proposals submitted to the AI Center of Excellence. The CoE has limited capacity, and the executive sponsor wants to approve all 12 for simultaneous execution. The AI CoE leader raises concerns about governance readiness and agent quality.

Question: According to Microsoft's AI CoE framework, what should the AI CoE do FIRST?

1. Evaluate each use case for business value, technical feasibility, risk level, and organizational readiness before prioritizing a subset for execution.
2. Begin delivering all 12 using Copilot Studio to minimize risk through the platform's built-in safeguards.
3. Approve all 12 and assign a governance lead to each project to ensure oversight.
4. Escalate to the legal team to validate compliance for all 12 simultaneously.

**Correct answer:** option 1

---

## Question 04/60

**Type:** single-select
**Instruction:** Select the correct response:

A global enterprise is deploying a SharePoint-based Copilot agent for cross-departmental policy guidance. Each department maintains its own SharePoint site with restricted access. A business leader requests that the agent be granted global read permissions via a service account so it can serve all employees regardless of their individual access levels.

What architectural boundary must the architect enforce?

1. Use a custom API connector to route all content queries through a centralized knowledge repository with elevated access
2. Enable agent-level admin override so the agent can bypass SharePoint permission boundaries
3. Configure a service account with global read permissions to enable uniform cross-department access
4. Enforce that agents inherit the requesting user's permissions and cannot access content the user cannot access

**Correct answer:** option 4

---

## Question 05/60

**Type:** true/false
**Instruction:** Select the correct response:

Statement: "For a high-volume enterprise workflow automation scenario that requires dynamic AI-driven insights, developer extensibility, and automated suggestions, combining generative pages, agent feed, and code-first enhancements is a recommended architectural pattern."12

1. True
2. False

**Correct answer:** option 1
**Typo (sic):** trailing "12"

---

## Question 06/60

**Type:** single-select
**Instruction:** Select the correct response:

A telecom provider has enabled Copilot in Dynamics 365 Customer Service. Licensing, security roles, and the Customer Service workspace are already in place. Supervisors report that Copilot case summaries misinterpret case categories, still use product names the company retired last year, and leave out the custom Issue Type and Service Tier fields, so escalation teams receive inconsistent handoff notes. The provider operates in a regulated industry with strict documentation standards.

What should the architect do to resolve the issue?

1. Add the current product catalog and SLA policy as knowledge articles so that Copilot's knowledge article suggestions use current terminology
2. Map the Issue Type and Service Tier fields for Copilot, exclude legacy fields, update option sets to current standardized terms, and use the structured summary format
3. Surface the Copilot case summaries on role-specific service forms and supervisor dashboards so that each role sees the right level of detail
4. Switch Copilot to the paragraph summary format so that agents receive a single cohesive narrative they can interpret in their own words

**Correct answer:** option 2

---

## Question 07/60

**Type:** single-select
**Instruction:** Select the correct response:

A healthcare company's Copilot for Service agent generates case resolution summaries that are automatically sent to patients via Power Automate flows — with no human review step. The compliance team has flagged this as a violation of their data handling policy. The business team argues that removing the review step improves resolution speed by 40%.

What action should the architect take?

1. Enable DLP policies to intercept outbound messages after they are generated
2. Restrict the Copilot model to reduce verbosity of summaries so risk exposure is minimized
3. Disable all automated flows until the vendor provides compliance certification for the Copilot model
4. Require human review before any externally generated Copilot content is sent to patients, and update the automation governance guardrails accordingly

**Correct answer:** option 4

---

## Question 08/60

**Type:** case-study scenario, true/false
**Instruction:** Select the correct response:
**Case study:** CHG shared text

CHG is experiencing inconsistent AI outputs across departments due to fragmented data sources and lack of unified business definitions. A proposal suggests simplifying the solution by relying only on existing data models and Copilot capabilities.

Statement:
This approach will provide consistent and governed cross-domain reasoning for CHG.

1. True
2. False

**Correct answer:** option 2

---

## Question 09/60

**Type:** single-select
**Instruction:** Select the correct response:

A financial services firm is scheduled for a production go-live of a new AI loan advisory agent. Reviewing the AI Release Readiness Checklist, the architect discovers that prompts have not been regression tested and monitoring dashboards have not been configured. The CTO is demanding deployment by end of day to support a high-visibility client demo.

What should the architect do?

1. Deploy to PROD since the demo is read-only and production data will not be modified
2. Deploy to PROD with the demo user operating under restricted permissions and complete the checklist next week
3. Deploy to PROD and manually shadow-monitor the agent session live during the demo
4. Delay the production release until prompts are regression tested and monitoring dashboards are operational, regardless of the demo deadline

**Correct answer:** option 4

---

## Question 10/60

**Type:** single-select
**Instruction:** Select the correct response:

A retail company is deploying an AI agent for customer collections summaries in Dynamics 365 Finance. The CFO also wants the agent to answer general regulatory finance questions using LLM capabilities to reduce analyst workload. The architect has not yet completed a risk assessment for LLM enablement in this regulated environment.

How should the architect advise the CFO?

1. Build a custom Azure OpenAI model to handle regulatory questions separately and bypass the governance review
2. Enable general knowledge immediately — the productivity gains outweigh the risk
3. Delay general knowledge enablement until risks are formally assessed and mitigated; keep the agent restricted to validated internal knowledge in the interim
4. Enable general knowledge in production and configure a compliance review process post-deployment

**Correct answer:** option 3

---

## Question 11/60

**Type:** single-select
**Instruction:** Select the correct response:

A government agency is deploying a Copilot Studio agent for benefits enrollment. All user questions follow predictable, structured patterns defined by a legal mandate. The agency requires deterministic responses with no generative behavior to meet audit requirements.5

Which language understanding approach should the architect configure?

1. NLU Boost with generative answers — to answer questions from internal SharePoint knowledge
2. Standard NLU — for strict intent matching with deterministic, non-generative responses
3. Generative AI orchestration — to handle open-ended user queries dynamically
4. Azure CLU — to support multilingual intent recognition across varied phrasing

**Correct answer:** option 2
**Typo (sic):** "requirements.5"

---

## Question 12/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: A logistics company asks its solution architect to build a multi-agent system with seven specialized agents — one each for dispatch, routing, inventory, billing, compliance, customer service, and analytics — all within the first project sprint. The development team has moderate AI skills. The solution architect reviews the requirements and finds that routing and dispatch can cover 80% of the business value independently.

Question: What is the most architecturally sound decision?

1. Immediately deploy using Foundry with a sequential orchestration pipeline across all seven agents.
2. Delay the full multi-agent design and first validate a single-agent or two-agent solution covering routing and dispatch, scaling only after validating complexity drivers.
3. Use Copilot Studio for all seven agents simultaneously to benefit from rapid, low-code deployment.
4. Accept the seven-agent design, as multi-agent systems provide better modularity and future-proofing.

**Correct answer:** option 2

---

## Question 13/60

**Type:** single-select
**Instruction:** Select the correct response:

A financial services organization wants to automate 40% of its manual loan-processing data entry using a Copilot Studio agent. The project sponsor estimates a 60% productivity gain in Year 1. However, the architecture team has not yet baselined current processing time, and no usage telemetry is available.1

As the solution architect, what should you do FIRST before building a ROI business case for executive approval?

1. Proceed to design the agent and collect ROI data during the pilot phase
2. Establish a baseline by measuring current task time, volume, and error rates before modeling ROI
3. Request Copilot Studio licensing immediately to access ROI analytics dashboards
4. Submit the ROI projections using industry benchmark data since no internal data exists

**Correct answer:** option 2
**Typo (sic):** "available.1"

---

## Question 14/60

**Type:** single-select
**Instruction:** Select the correct response:

A business unit requests urgent deployment of a custom connector that integrates an external market intelligence vendor into Copilot for Dynamics 365 Sales. The connector is built and tested, but the legal team has not reviewed the third-party vendor's privacy policy or data terms. The business sponsor insists on a same-week launch.7

What should the architect recommend?

1. Enable the connector in the dev environment only until legal review is complete
2. Delay deployment until legal and compliance review of the external data source is completed
3. Deploy the connector immediately and schedule the legal review for post-launch
4. Certify the connector organization-wide to streamline the compliance review process

**Correct answer:** option 2
**Typo (sic):** "launch.7"

---

## Question 15/60

**Type:** single-select
**Instruction:** Select the correct response:

An organization is designing a governance framework for a Copilot agent that handles sensitive HR compensation data. The HR Director proposes using a shared cloud identity across DEV, TEST, and PROD environments to reduce identity management overhead and cut operational costs. The architect must evaluate this proposal.

What is the architect's correct guidance?

1. Assign a unique cloud identity per agent per environment — DEV, PRE-PROD, and PROD — recording ownership, version, and lifecycle metadata for each
2. Accept the shared identity model and apply environment-specific DLP policies to compensate for the risk
3. Use a shared identity but restrict its permissions to read-only in non-production environments
4. Allow the shared identity between DEV and TEST only, with a separate identity for PROD

**Correct answer:** option 1
**Typo (sic):** the stem says "TEST" and option 1 says "PRE-PROD"

---

## Question 16/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: A healthcare organization in the European Union is planning to deploy a patient-facing AI assistant that will help users book appointments and retrieve general health FAQs. The legal team flags GDPR obligations and the EU AI Act as potentially applicable. The project sponsor wants to skip the regulatory review to accelerate the timeline.

Question: What should the solution architect do FIRST?

1. Implement Azure AI Content Safety and assume it covers all regulatory requirements.
2. Conduct a regulatory evaluation across applicable jurisdictions before finalizing the architecture.
3. Deploy to a non-EU region to avoid EU AI Act compliance obligations.
4. Proceed with deployment since the agent only retrieves public FAQs and poses minimal risk.

**Correct answer:** option 2

---

## Question 17/60

**Type:** single-select
**Instruction:** Select the correct response:

An insurance company's Power Automate-based claims processing flow is experiencing intermittent failures when connecting to a downstream policy management system. The failures occur during peak load and cause incomplete claims records. The system has no retry logic or fallback path configured.10

Which Power Platform Well-Architected pillar is primarily being violated, and what should the architect recommend?

1. Performance Efficiency — offload tasks to Azure Functions
2. Operational Excellence — implement ALM with Azure DevOps
3. Reliability — add retry policies and configure redundant connectors with failover paths
4. Security — apply DLP policies to prevent connector exposure

**Correct answer:** option 3
**Typo (sic):** "configured.10"

---

## Question 18/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:
**Case study:** CHG shared text

You are the Solution Architect for CHG. The CTO requests deployment of four AI agents within 90 days. However, CHG currently lacks an AI Center of Excellence, has no governance framework, and handles HIPAA-regulated patient data.

You must recommend the first agent to deploy to demonstrate measurable business value while minimizing implementation and compliance risk.

Question:
Which agent should you prioritize?

1. Field Service Routing Agent, because it introduces multi-agent orchestration capabilities
2. Patient Intake Orchestration Agent, because it directly impacts patient operations
3. HR Policy Q&A Agent, because it uses existing Microsoft 365 data with minimal compliance risk
4. Claims Summarization Agent, because it processes the highest volume of data

**Correct answer:** option 3

---

## Question 19/60

**Type:** case-study scenario, matching
**Instruction:** Match each item to a choice:
**Case study:** CHG shared text

Scenario:
You are aligning solution design decisions across CHG’s AI use cases.

**Items:**
1. Routing agent must process multiple dependent steps
2. HR agent requires consistent responses across departments
3. Claims agent needs HIPAA-compliant processing and auditing
4. Patient intake crosses regulated system boundaries

**Choices:**
1. Custom platform supporting compliance pipelines
2. Sequential orchestration for controlled execution
3. Centralized prompt governance and templates
4. Multi-agent architecture with boundary separation

**Correct answer:**
- Routing agent must process multiple dependent steps: Sequential orchestration for controlled execution
- HR agent requires consistent responses across departments: Centralized prompt governance and templates
- Claims agent needs HIPAA-compliant processing and auditing: Custom platform supporting compliance pipelines
- Patient intake crosses regulated system boundaries: Multi-agent architecture with boundary separation

---

## Question 20/60

**Type:** single-select
**Instruction:** Select the correct response:

An enterprise architect is designing a Teams-based AI agent for a cross-functional project team. The goal is to allow team members to retrieve project documents, summarize recent channel discussions, and automate task creation from messages. The architect must decide the grounding strategy before configuring the agent.

Which grounding approach should the architect establish FIRST?

1. Use SharePoint sites as the primary knowledge source, ensuring content is well-structured and tagged
2. Enable external web search to supplement any missing project information gaps
3. Use Microsoft Graph as the primary retrieval engine to maximize cross-tenant content coverage
4. Use Azure Blob Storage to host project documents and expose them via a custom connector

**Correct answer:** option 1

---

## Question 21/60

**Type:** single-select
**Instruction:** Select the correct response:

A solution architect is preparing to release a new AI Copilot agent for case summarization in Dynamics 365 Customer Service. The agent has passed DEV and TEST validation. The product owner is pushing for a direct deployment to PROD to meet a customer launch deadline. The UAT/PRE-PROD environment has not been used in this release cycle.

What should the architect do FIRST?

1. Export the managed solution package and push it to PROD via Azure DevOps with monitoring alerts enabled
2. Re-run regression tests in the DEV environment using production data to save time
3. Stage the agent in PRE-PROD for final business acceptance, performance, safety, and compliance validation before deploying to PROD
4. Deploy to PROD immediately and use post-deployment telemetry to catch issues

**Correct answer:** option 3

---

## Question 22/60

**Type:** case-study scenario, matching
**Instruction:** Match each item to a choice:
**Case study:** CHG shared text

Scenario:
You are establishing an AI operating model at CHG to support governance, deployment, and ongoing operations.

**Items:**
1. Define AI use cases and architecture approach
2. Establish secure landing zones and environments
3. Define governance and compliance policies
4. Monitor deployed agents and manage operations

**Choices:**
1. Solution architect
2. Platform engineering team
3. Shared responsibility between architecture and platform teams
4. Security and compliance team

**Correct answer:**
- Define AI use cases and architecture approach: Solution architect
- Establish secure landing zones and environments: Platform engineering team
- Define governance and compliance policies: Security and compliance team
- Monitor deployed agents and manage operations: Shared responsibility between architecture and platform teams

---

## Question 23/60

**Type:** true/false
**Instruction:** Select the correct response:

An IT lead at a financial services firm argues that storing service principal credentials in encrypted Azure Key Vault secrets is functionally equivalent to using managed identities for AI agent-to-Azure authentication, since both provide secure, governed access to Azure resources. The lead recommends using Key Vault credentials to maintain flexibility for multi-cloud deployments.

TRUE or FALSE: "Storing encrypted service principal credentials in Azure Key Vault is an acceptable substitute for managed identities when securing AI agent-to-Azure authentication in an enterprise AI deployment.

1. True
2. False

**Correct answer:** option 2
**Typo (sic):** closing quote missing

---

## Question 24/60

**Type:** single-select
**Instruction:** Select the correct response:

A retail organization wants to give warehouse staff access to demand planning insights through Copilot. Staff rarely leave the operational workspace view. Two options are under discussion: a sidecar Copilot experience or an embedded AI approach. The architect must select the best fit.

Which AI experience model best fits this scenario, and why?

1. External orchestration — because it allows cross-application automation
2. Embedded AI — because it surfaces insights directly within the workspace, reducing navigation overhead
3. Sidecar Copilot — because it supports natural language chat and is easier to configure
4. Sidecar Copilot — because it supports workflow summaries across modules using standardized entity metadata

**Correct answer:** option 2

---

## Question 25/60

**Type:** true/false
**Instruction:** Select the correct response:

A solution architect is designing a SharePoint agent for an enterprise where multiple departments have different access levels. A business leader argues that since the agent is an AI system — not a human user — it should be granted elevated permissions to access all site content so it can serve all employees equally, regardless of individual access rights.

TRUE or FALSE: "Microsoft 365 agents can be configured with elevated admin-level access to override SharePoint security boundaries and retrieve content on behalf of all users, regardless of their individual permissions

1. True
2. False

**Correct answer:** option 2
**Typo (sic):** closing quote missing

---

## Question 26/60

**Type:** true/false
**Instruction:** Select the correct response:

Statement: "When building an executive ROI business case for an AI agent, a solution architect should present only the expected-case savings projection, since conservative and optimistic bands add unnecessary complexity for stakeholders."

1. True
2. False

**Correct answer:** option 2

---

## Question 27/60

**Type:** single-select
**Instruction:** Select the correct response:

A logistics company is building a multi-agent AI system in Azure AI Foundry. The system handles three task types: simple package status lookups, moderately complex route optimization queries, and highly complex supply chain disruption analysis requiring deep reasoning.4

How should the architect configure the model router to balance cost and performance?

1. Use weighted routing to distribute all tasks equally across all available models
2. Route all three task types to a single GPT-4 LLM for consistency
3. Use static routing rules: SLM for simple tasks, fine-tuned model for moderate tasks, LLM for complex tasks
4. Route all tasks to an SLM to reduce token costs uniformly

**Correct answer:** option 3
**Typo (sic):** "reasoning.4"

---

## Question 28/60

**Type:** single-select
**Instruction:** Select the correct response:

A retail enterprise is deploying a production Copilot agent that connects to multiple Azure-hosted backend services. The development team has embedded service principal credentials directly into the agent's configuration files to simplify deployment. The security architect raises a concern about credential rotation cycles and secret exposure risk. The team argues that encrypting the config files is sufficient.

1. Encrypt the configuration files using AES-256 and restrict file access to production admins only
2. Rotate the embedded credentials every 30 days using an automated Key Vault script
3. Replace embedded secrets with managed identities for agent-to-Azure authentication to remove secrets entirely and simplify rotation
4. Store credentials in Azure Key Vault and reference them dynamically from the agent configuration

**Correct answer:** option 3
**Portal note:** no question sentence appears after the scenario

---

## Question 29/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: An enterprise is deploying a generative AI agent using Microsoft Foundry. The agent must call three external APIs for product pricing, inventory, and shipping. The security team mandates that no sensitive customer data should be stored persistently, and all API calls must be restricted to approved domains.

Which combination of constraints should the solution architect enforce?

1. Use public networking for all API calls to reduce latency, and set connector scoping to maximum to ensure comprehensive data retrieval.
2. Enable persistent message logging for audit purposes, grant broad API access to improve agent performance, and apply Azure Content Safety.
3. Store all interactions in Dataverse for auditability and open API gateway access to all third-party domains.
4. Define ephemeral memory policy, implement least-privilege permissions per tool, and restrict external tool calls to allow-listed domains.

**Correct answer:** option 4

---

## Question 30/60

**Type:** single-select
**Instruction:** Select the correct response:

A manufacturing company is extending the built-in Dynamics 365 Finance & Operations (F&O) Copilot agent with Copilot client plugins. Procurement managers want to use the agent chat for three requests: checking the open purchase order value for a vendor, confirming whether the vendor's latest insurance certificate—stored in a SharePoint library—is still valid, and submitting the vendor's updated bank details to the company's external procurement portal for approval. The CFO requires every response to come from an authoritative source, and managers must only see and change data that their roles allow.
Which design should the architect implement?

1. Answer the purchase order value from F&O data and the certificate from SharePoint, and add the portal's bank-details procedure as a knowledge file that the agent can explain to users
2. Answer all three requests from F&O data, because the F&O agent answers questions using system data and can create records directly in F&O
3. Answer the purchase order value from F&O data, retrieve the certificate from the SharePoint library as an external knowledge source, and submit the bank details through a plugin that respects F&O security roles
4. Answer the purchase order value from F&O data, enable general knowledge for the certificate check, and run the portal plugin under elevated access so every manager can submit changes

**Correct answer:** option 3

---

## Question 31/60

**Type:** single-select
**Instruction:** Select the correct response:

An enterprise running Dynamics 365 Finance & Operations has built three Copilot Studio agents for HR, Finance, and Supply Chain. During month-end close the agents pass work to one another, but each one interprets shared business data differently—for example, vendor status values and financial dimensions—so their cross-domain answers conflict. The architect plans to use the Model Context Protocol (MCP) so that all three agents reference the same standardized business context, while data access stays governed by user identity.

Which MCP integration pattern should the architect apply?

1. Context-driven reasoning, where each agent independently retrieves real-time MCP context so its own answers reflect authoritative business rules
2. Multi-agent collaboration via MCP, where MCP standardizes the data every agent can reference to improve cross-domain collaboration
3. Workflow-integrated agents, where each agent uses MCP to drive approvals, escalate exceptions, and summarize the status of close tasks
4. Export the F&O data entities to documents and upload the same files as knowledge sources in all three agents for consistency

**Correct answer:** option 2

---

## Question 32/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: An organization's AI CoE was established 18 months ago with a centralized model, approving every AI project and owning all delivery. Business units are now complaining about delays. The CoE has successfully standardized governance frameworks and published reusable AI templates that product teams have adopted.

Question: What is the most appropriate NEXT step for the AI CoE's operating model evolution?

1. Maintain the centralized model — it ensures consistent governance and prevents ungoverned AI adoption.
2. Dissolve the CoE entirely, as product teams are now self-sufficient.
3. Expand the CoE team to handle the increased demand from business units.
4. Transition to a hybrid or advisory CoE model, where product teams take ownership of delivery while the CoE maintains standards and acts as a consultant.

**Correct answer:** option 4

---

## Question 33/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: A government agency is deploying an AI agent that assists officers in reviewing case files and producing preliminary recommendations. The agency's governance team mandates that no AI system should make final decisions autonomously on any case. The solution architect is asked to design the enforcement mechanism.

Question: Which control best enforces the governance mandate?

1. Define explicit behavior envelopes in the agent configuration: "Agent may summarize and recommend; Agent may not decide or execute case outcomes," combined with mandatory human-in-the-loop checkpoints for high-impact actions.
2. Configure the agent with lower model temperature to reduce confidence in outputs.
3. Add a disclaimer in the agent's welcome message stating it does not make final decisions.
4. . Use Azure AI Content Safety to block any output that contains decision language.

**Correct answer:** option 1
**Typo (sic):** option 4 starts with ". "

---

## Question 34/60

**Type:** single-select
**Instruction:** Select the correct response:

A professional services firm wants to deploy Microsoft 365 Copilot for Sales. During pre-deployment validation, the architect discovers that several CRM opportunity fields are incomplete and that sales documents stored in SharePoint do not have sensitivity labels applied. The business owner wants to begin rollout within the week.

What must the architect complete FIRST before enabling Copilot for Sales?

1. Ensure CRM fields are complete, standardized, and SharePoint documents have proper sensitivity labels applied
2. Configure Power Automate flows to automate proposal drafting workflows
3. Enable Copilot for Sales licenses and proceed with a limited pilot
4. Map seller roles to Dynamics 365 opportunity records and test email summarization

**Correct answer:** option 1

---

## Question 35/60

**Type:** single-select
**Instruction:** Select the correct response:

An enterprise AI agent in a legal firm operates in two distinct modes: it retrieves case documents on behalf of a logged-in attorney during active sessions, and it performs overnight background batch analysis on case sentiment data without user interaction. A developer proposes using a single elevated service account for both modes to simplify identity management.

What is the correct authorization architecture the architect should enforce?

1. Propagate the attorney's permissions when the agent acts on their behalf; use a narrowly scoped service role when the agent acts as itself for background batch processing
2. Use a single managed identity scoped to the highest-permission level so both modes always succeed
3. Use OAuth client credentials for all modes to standardize authentication across both scenarios
4. Use a single elevated service account with full permissions to cover both operating modes

**Correct answer:** option 1

---

## Question 36/60

**Type:** single-select
**Instruction:** Select the correct response:

A financial services AI agent processing customer loan applications is flagged by the SOC for exhibiting unusual inference patterns — returning unexpected data fragments and potentially exposing customer PII in response outputs. The incident is unconfirmed but escalating rapidly. A business manager suggests waiting 24 hours to gather more evidence before taking technical action.

What should the architect do FIRST?

1. Increase monitoring verbosity on the agent and wait 24 hours to determine whether the pattern stabilizes
2. Re-run all recent prompts against the previous model version to compare output differences
3. Notify the Data Protection Officer and wait for their formal guidance before taking any technical action
4. Disable the compromised model endpoint, preserve inference logs and model artifacts for forensic analysis, and initiate rollback procedures to restore the prior model version

**Correct answer:** option 4

---

## Question 37/60

**Type:** single-select
**Instruction:** Select the correct response:

A manufacturing company wants to build a Copilot Studio autonomous agent to manage supplier follow-up workflows. The business goal is to send automated reminders to overdue suppliers, update ERP records, and escalate unresolved cases to procurement managers.6

According to agent design best practices, what should the architect do FIRST?

1. Connect all ERP tables as knowledge sources to maximize agent context
2. Configure event triggers for all inbound supplier communications
3. Start with one high-value, well-scoped workflow before expanding agent scope
4. Deploy the agent to Microsoft Teams for user acceptance testing immediately

**Correct answer:** option 3
**Typo (sic):** "managers.6"

---

## Question 38/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: A financial services firm needs to deploy an AI agent that can execute multi-step loan approval workflows, integrate with three internal APIs, and enforce strict separation of duties between teams. The compliance team requires full auditability of every agent action. The IT team has strong developer expertise.

Question: Which platform architecture decision best satisfies all stated constraints?

1. Deploy using Copilot Studio with prebuilt connectors, relying on its built-in safety filters for compliance.
2. Build using Microsoft Foundry with role-scoped agents, explicit action boundaries, evaluation pipelines, and audit trails.
3. Use Microsoft 365 Copilot (SaaS) as a productivity-first approach, minimizing customization effort.
4. Use GPUs and containers to host a custom model for maximum compliance isolation.

**Correct answer:** option 2

---

## Question 39/60

**Type:** single-select
**Instruction:** Select the correct response:

A healthcare organization is beginning its AI adoption journey using the Cloud Adoption Framework. The leadership team has agreed on high-level objectives such as improving patient satisfaction and reducing administrative workload, but has not yet identified specific AI use cases or assessed data quality.9

What is the NEXT step the architect should take?

1. Assess AI feasibility by evaluating data quality, security, and model appropriateness
2. Identify measurable AI scenarios with high feasibility and high business impact
3. Establish program governance and Responsible AI standards before proceeding
4. Immediately begin configuring Copilot Studio agents for appointment scheduling

**Correct answer:** option 2
**Typo (sic):** "quality.9"

---

## Question 40/60

**Type:** single-select
**Instruction:** Select the correct response:

A financial services firm is deploying Copilot within Dynamics 365 Finance to support regulatory audit workflows. The business sponsor wants to enable general LLM knowledge so that auditors can ask broad natural-language questions beyond internal documents. The CISO has mandated that all AI-generated responses must derive exclusively from validated, internally controlled content to meet regulatory compliance standards.

What should the architect do?

1. Enable general knowledge to improve natural language flexibility for auditors
2. Restrict general knowledge and configure Copilot to use only validated internal knowledge sources
3. Escalate to the business sponsor to obtain executive approval before enabling LLM-based knowledge
4. Deploy Copilot in pilot mode with general knowledge enabled and monitor for compliance violations

**Correct answer:** option 2

---

## Question 41/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: An insurance company is designing a multi-agent claims processing solution. The workflow requires: (1) extracting claim details, (2) translating foreign-language documents, (3) running a QA validation on completeness, and (4) routing to the appropriate team. Each step must complete before the next begins, and any failure must halt the pipeline.

Question: Which orchestration pattern should the architect select?

1. Concurrent orchestration, so all agents process in parallel to reduce latency.
2. Group chat orchestration, so agents negotiate the task sequence dynamically.
3. Sequential orchestration, where each agent processes in a deterministic stage-by-stage pipeline.
4. Handoff orchestration, so each agent decides independently who to route to next.

**Correct answer:** option 3

---

## Question 42/60

**Type:** single-select
**Instruction:** Select the correct response:

A bank deploys an autonomous Copilot agent that automatically approves or denies personal loan applications based on AI-generated credit assessments. After launch, the compliance team discovers that the agent produces denial decisions without any explanation to applicants and with no human review step.11

Which two Responsible AI principles are MOST directly violated?

1. Reliability and Privacy
2. Security and Inclusiveness
3. Transparency and Accountability
4. Fairness and Inclusiveness

**Correct answer:** option 3
**Typo (sic):** "step.11"

---

## Question 43/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: A retail enterprise wants to deploy an AI agent to handle product recommendation queries across 50,000 daily customers. The CTO demands a 3-week go-live. The data engineering team warns that product catalog data is outdated, inconsistently labeled, and spread across three legacy systems. The business team insists the agent should still launch on time.

Question: As the solution architect, what is the FIRST action you should take?

1. Build a custom SLM trained on historical product data to compensate for data quality gaps.
2. Begin building the agent in Copilot Studio immediately, as it supports rapid deployment and can be refined post-launch.
3. Deploy the agent using Azure AI Foundry with private networking to handle the complexity of multiple data sources.
4. Defer the agent launch and mandate a data quality remediation effort, as agent reliability depends on grounding data quality and freshness.

**Correct answer:** option 4

---

## Question 44/60

**Type:** single-select
**Instruction:** Select the correct response:

During a monthly operations review, the architect notices a significant spike in guardrail intervention events for a deployed customer service agent over the past two weeks. User satisfaction scores have declined, and several conversations were abandoned after the guardrail blocked responses. The operations manager recommends temporarily disabling guardrails to restore service quality.

What is the MOST appropriate diagnostic step the architect should take?

1. Roll back the agent to its previous release version immediately
2. Expand the knowledge base by adding more documents to broaden agent response coverage
3. Disable guardrails temporarily to resume normal service and restore satisfaction scores quickly
4. Analyze telemetry for guardrail trigger patterns and review conversation transcripts to identify whether guardrails are misconfigured or legitimately blocking risk

**Correct answer:** option 4

---

## Question 45/60

**Type:** true/false
**Instruction:** Select the correct response:

A DevOps lead recommends consolidating the DEV and TEST environments into a single shared environment to reduce infrastructure costs for an AI agent development project. The lead argues that since both are non-production environments with no customer data, the risk of merging them is negligible.

TRUE or FALSE: "Consolidating DEV and TEST into a single shared AI development environment is an acceptable cost-optimization strategy that does not compromise ALM governance integrity."

1. True
2. False

**Correct answer:** option 2

---

## Question 46/60

**Type:** case-study scenario, true/false
**Instruction:** Select the correct response:
**Case study:** CHG shared text

You are reviewing the design of a Patient Intake Agent. The proposed design:

Automatically commits patient records

Uses generative responses

Has no human approval checkpoints

Does not include content safety controls

Statement:
This design is acceptable because built-in Copilot safeguards are sufficient for regulated healthcare workloads.

1. True
2. False

**Correct answer:** option 2

---

## Question 47/60

**Type:** true/false
**Instruction:** Select the correct response:

A product manager argues that prompt injection vulnerabilities are only relevant for public-facing consumer chatbots, not for internal enterprise AI agents — because internal users are trusted, authenticated employees operating under corporate policy. The manager wants to skip input/output filtering controls to reduce deployment complexity for an internal agent.

TRUE or FALSE: "Prompt injection vulnerabilities only affect public-facing AI agents and do not require mitigation controls in internal enterprise AI agents used by authenticated employees."

1. True
2. False

**Correct answer:** option 2

---

## Question 48/60

**Type:** single-select
**Instruction:** Select the correct response:

A global pharmaceutical company needs a conversational AI agent to assist regulatory compliance officers. The process involves highly proprietary compound data, strict FDA-governed decision workflows, and internal IP that cannot be shared with any external vendor. The organization has a mature AI engineering team.3

Which AI development approach should the architect recommend?

1. Extend — Use Azure AI Foundry with a fine-tuned model connected to SharePoint
2. Extend — Customize Copilot Studio with grounding documents from SharePoint
3. Build — Develop a fully custom AI solution to maintain data control and regulatory compliance
4. Buy — Use a prebuilt Microsoft 365 Copilot solution to accelerate time-to-value

**Correct answer:** option 3
**Typo (sic):** "team.3"

---

## Question 49/60

**Type:** single-select
**Instruction:** Select the correct response:

A solution architect is beginning the ALM design for a new AI-powered sentiment detection feature in Dynamics 365 Customer Service. The development team is eager to start building prompts and configuring conversation boosters. The architect must determine the correct first step before any development activity begins.

What should the architect do FIRST?

1. Define AI use cases, required data sources, customer data flows, sensitivity labels, and compliance constraints
2. Package and version the agent assets inside a solution file using semantic versioning
3. Set up environment variables for connectors, API endpoints, and knowledge indices
4. Build prompts for sentiment classification and configure conversation boosters in Copilot

**Correct answer:** option 1

---

## Question 50/60

**Type:** true/false
**Instruction:** Select the correct response:

Statement: "A custom connector built in Power Automate can be created in any Power Platform environment, including the default environment, as long as the correct OpenAPI definition and OAuth 2.0 authentication are configured."7

1. True
2. False

**Correct answer:** option 2
**Typo (sic):** trailing "7"

---

## Question 51/60

**Type:** single-select
**Instruction:** Select the correct response:

A public-facing AI customer support agent for a bank allows users to upload PDF attachments as part of their service requests. During red team testing, the security team discovers that attackers have embedded hidden override instructions within uploaded PDFs, successfully steering the agent to bypass its system-level safety instructions and return restricted account information.

What is the MOST effective mitigation the architect should implement?

1. Disable PDF upload support entirely to eliminate the attack vector
2. Enable daily manual review of all uploaded files by a security analyst
3. Add CAPTCHA verification to the upload form to ensure only human users can submit files
4. Strengthen input and output filtering — strip unsafe embedded content and HTML from inputs, limit accepted file types, apply safety filters on model outputs, and block code execution attempts

**Correct answer:** option 4

---

## Question 52/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:
**Case study:** CHG shared text

Scenario:
You are designing the Claims Summarization Agent. The solution requires:

Transformation of inconsistent data from Azure Data Lake

HIPAA-compliant audit logging at the data level

Integration with custom data pipelines

The team suggests using Copilot Studio for faster delivery.

Question:
which is the best platform choice accomplish all the requirements ?

1. Microsoft Foundry to support custom pipelines and compliance controls
2. Copilot Studio with Azure AI Search for faster deployment
3. Microsoft 365 Copilot because it provides built-in retrieval
4. Containerized model deployment to isolate workloads

**Correct answer:** option 1
**Typo (sic):** "which is the best platform choice accomplish all the requirements ?"

---

## Question 53/60

**Type:** true/false
**Instruction:** Select the correct response:

An operations manager at a regional bank insists that since Copilot for Service generates high-quality case resolution summaries, the human review step in the Power Automate flow sending summaries to customers is unnecessary overhead. Removing it would reduce case handling time by 35% and improve the team's SLA performance metrics.

TRUE or FALSE: "In a governed enterprise Copilot for Service deployment, human review before sending externally generated Copilot content to customers is an optional step that architects can remove to improve operational speed and SLA performance."

1. True
2. False

**Correct answer:** option 2

---

## Question 54/60

**Type:** case-study scenario, multi-select
**Instruction:** Select the correct response(s):
**Case study:** CHG shared text

You are designing a Field Service Routing solution that:

Retrieves technician data from Dynamics 365

Uses HIPAA-sensitive patient location data

Triggers workflows via Power Automate

Escalates complex cases to supervisors

You must design a secure and scalable multi-agent architecture.

Question:
Which design decisions are appropriate? (Select ALL that apply)

1. Design a sequential workflow for controlled end-to-end processing
2. Use parallel processing where independent data retrieval tasks exist
3. Host all models in isolated compute environments by default
4. Separate agents based on security boundaries (patient data vs operations)
5. Use a single agent to manage all operations and simplify architecture

**Correct answer:** options 1, 2, 4

---

## Question 55/60

**Type:** single-select
**Instruction:** Select the correct response:

A manufacturing company has deployed three Copilot agents in production. During a quarterly review, the Analytics Coach shows an 88% success rate, 3.2-second average response time, and 21 logged issues—the lowest performer in the portfolio. The product owner is requesting an immediate fix. The architect must determine what to do first.

What should the architect do FIRST?

1. Immediately update the knowledge files and republish the agent
2. Disable the Analytics Coach temporarily to prevent further issue accumulation
3. Review conversation transcripts and telemetry to identify root cause categories driving the failures
4. Escalate to the vendor and request model replacement

**Correct answer:** option 3

---

## Question 56/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:

Scenario: A pharmaceutical company needs an AI model to classify drug interaction reports with high accuracy. The data is highly domain-specific, regulatory restrictions prevent data from leaving a specific sovereign region, and model response latency must be under 200ms. The IT budget is moderate.

Question: Which model architecture decision is most appropriate?

1. Use a general-purpose LLM via Azure OpenAI, as it provides the best reasoning capability across complex documents.
2. Deploy a customized Small Language Model (SLM) trained on domain-specific data, hosted within the sovereign region.
3. Build a multi-agent system where one agent retrieves documents and another classifies them using a general LLM.
4. Use Microsoft 365 Copilot with a custom knowledge base of drug interaction documents.

**Correct answer:** option 2

---

## Question 57/60

**Type:** single-select
**Instruction:** Select the correct response:

A global retailer has deployed several AI agents across ten departments. After a four-week user training campaign, the COO asks the solution architect for a monitoring view that shows which departments still have low agent usage or face operational barriers, and that measures whether adoption improves week over week. Copilot analytics dashboards are not yet available in the organization's tenant. The operations team already uses Azure Monitor for latency and error alerts.

Which tool should the architect recommend to meet the COO's requirement?

1. Copilot and agent analytics dashboards, to track agent invocation frequency, task completion trends, and common user queries
2. Power Platform Admin Center, to review environment health, connector usage and limits, and DLP rule impact across environments
3. Azure Monitor with Log Analytics, extending the existing workspace with KQL queries for throughput, latency, and error trends
4. Microsoft 365 Admin Analytics, to track usage volume and engagement, find low-usage departments, and measure week-over-week change

**Correct answer:** option 4

---

## Question 58/60

**Type:** single-select
**Instruction:** Select the correct response:

After deploying an enterprise AI agent, the operations team reports severe alert fatigue. The current monitoring setup routes all logs — routine access events, low-level debug traces, cost events, and critical security anomalies — into a single alerting channel. Important security signals are being missed. The team suggests simply disabling non-critical alerts to solve the problem.

What should the architect redesign to properly address this?

1. Move all logs to a third-party SIEM and let the security team manage all routing independently
2. Build dedicated dashboards for quality, safety, and cost; configure alerts specifically for anomalies and budget thresholds; and route security alerts to SOC workflows for triage and escalation
3. Disable all non-critical alerts and retain only system downtime notifications
4. Reduce log verbosity to errors only and suppress informational and debug-level events

**Correct answer:** option 2

---

## Question 59/60

**Type:** single-select
**Instruction:** Select the correct response:

A solution architect has uploaded new compliance policy documents as a knowledge source for a Copilot agent in Dynamics 365. The upload completed but the knowledge source status still shows "Processing." The business owner is pressing for immediate publication to meet a regulatory go-live deadline. The architect must decide how to respond.

What should the architect do?

1. Publish the agent with a disclaimer to users that knowledge may be incomplete
2. Wait for the knowledge source to show "Ready," perform scenario-based testing, and then publish
3. Publish the agent immediately to meet the deadline and patch any knowledge issues post-deployment
4. Replace the new documents with an older version that already has a Ready status

**Correct answer:** option 2

---

## Question 60/60

**Type:** true/false
**Instruction:** Select the correct response:

An architect has successfully deployed an AI agent that has reached a 96% success rate after three months in production — matching the Finance Assistant benchmark. The project manager proposes reducing the monitoring cadence to ad-hoc reviews only when user complaints are escalated, arguing that the high success rate proves the agent is stable and self-sustaining.

TRUE or FALSE: "Once an AI agent reaches a high success rate, architects can safely reduce monitoring to ad-hoc reviews and focus improvement cycles only when issues are escalated by users."

1. True
2. False

**Correct answer:** option 2
