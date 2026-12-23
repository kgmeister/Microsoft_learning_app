# MS Level Up GH-300 Question Bank

## Header

**Repeat pairs:** none. These pairs test the same concept but are separate questions: 05/60 and 13/60; 08/60 and 47/60; 11/60 and 59/60; 25/60 and 42/60; 32/60 and 40/60; 49/60 and 54/60; 55/60 and 56/60.

**Answer source:** all 60 answers are my own, and Gareth confirmed all of them as correct after the set.

**Flagged items:**
- 17/60 and 37/60: the answers follow older plan material that reserves internal codebase context for Copilot Enterprise. Current GitHub features also give Business users repository context.
- 53/60: GitHub now also lists Copilot Max and a student plan. Neither is a choice in this question.
- 05/60, 09/60, 11/60, 13/60, 38/60, 55/60, 56/60 and 59/60: these use the gh copilot extension syntax, which GitHub has retired in favor of Copilot CLI.

**Text edits:** portal typos are corrected (stray leading periods, missing closing periods and one broken line), so wording differs slightly from the portal in the case text and in 04, 06, 09, 10, 17, 18, 25, 26, 28, 31, 35, 39, 41, 42, 46, 53, 56 and 59.

**Shared case-study section:** Contoso Global Engineering, used by 20/60, 24/60, 30/60, 37/60, 47/60, 52/60, 59/60.

**Numbering:** options, items and choices are numbered by on-screen order.

---

## Shared case study: Contoso Global Engineering

Contoso Global Engineering has 12,000 developers and is adopting GitHub Copilot across multiple development teams.

The organization has the following requirements:

Developers need real-time code completion, code explanations, unit test generation, documentation assistance, and refactoring support.

Some teams maintain sensitive repositories that must not be used as context for AI-assisted development.

Developers must validate all AI-generated code for correctness, security vulnerabilities, and licensing concerns before merging.

Enterprise architects want developers to receive assistance based on internal repositories and organizational documentation.

Several teams report that Copilot responses are often irrelevant because prompts either lack sufficient context or reference an entire workspace when only a specific file or method is relevant.

DevOps engineers want natural-language command suggestions and command explanations within terminal workflows.

Certain teams require reusable Copilot agents for recurring development activities.

IT administrators want centralized governance, access management, and enterprise security controls.

---

## Question 01/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A company is introducing AI-assisted development workflows for security remediation, documentation updates, and dependency management.

The governance board wants to ensure that AI-assisted changes meet the organization's reliability and safety requirements before broader adoption.

Which practices would support reliability and safety in this environment?

1. Review generated changes for unintended side effects and downstream impacts.
2. Monitor the behavior and effectiveness of AI-assisted workflows over time.
3. Test AI-generated changes before deployment.
4. Assume that repeated generation of similar outputs proves the solution is reliable.
5. Evaluate how the solution might behave under unexpected conditions, misuse, or manipulation.

**Correct answer:** options 1, 2, 3, 5

---

## Question 02/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer asks Copilot to update an order-processing API. The prompt provides only a brief request:

"Add support for expedited shipping."

The generated implementation introduces breaking changes because it does not account for the existing API contract, related validation logic, or downstream service dependencies.

What should the developer do first to improve response quality?

1. Upgrade to a different Copilot subscription plan.
2. Remove the task description entirely and let Copilot infer the requirements.
3. Open every file in the repository regardless of relevance.
4. Add the relevant API contract, neighboring code context, expected behavior, and constraints while keeping the request focused.

**Correct answer:** option 4

---

## Question 03/60

**Type:** true/false
**Instruction:** Select the correct response:

An organization deploys an AI-assisted development platform and publishes a short announcement stating:

"This company uses AI in software development."

No additional information is provided about system capabilities, limitations, governance controls, review processes, or audit mechanisms.

The organization claims that it has fully satisfied the Responsible AI principle of transparency.

1. True
2. False

**Correct answer:** option 2

---

## Question 04/60

**Type:** single-select
**Instruction:** Select the correct response:

A security team requests a new authentication component for an internal application.

A developer enters the following prompt:

Create a secure authentication function.

The generated code compiles successfully but fails organizational requirements for password validation, token handling, and auditing.

Which action is most likely to improve the relevance of future Copilot responses?

1. Remove security requirements from the prompt so Copilot can choose the best implementation on its own.
2. Ask Copilot to generate a larger implementation with more code.
3. Ask Copilot to generate whichever authentication implementation is most commonly used online.
4. Rewrite the prompt to include authentication requirements, constraints, expected inputs, outputs, and organizational security expectations.

**Correct answer:** option 4

---

## Question 05/60

**Type:** true/false
**Instruction:** Select the correct response:

A platform engineering team configures the ghcs alias to allow approved Copilot-generated commands to be executed more efficiently after review.

One engineer states:

Because the command is generated by Copilot and executed through the approved workflow, review is no longer necessary.

The engineer's statement is correct.

1. True
2. False

**Correct answer:** option 2

---

## Question 06/60

**Type:** single-select
**Instruction:** Select the correct response:

A Cloud Agent is assigned to update vulnerable dependencies and submit a pull request. The pull request is created successfully, but the CI pipeline fails repeatedly during validation.

Some team members propose immediately granting additional permissions or bypassing testing to accelerate delivery. Others want to merge the pull request because the agent identified a known vulnerability.

What is the most responsible next step?

1. Merge the pull request because the changes were generated by a Cloud Agent.
2. Grant broad permissions to the agent without determining the root cause of the failure.
3. Investigate the CI failures, generated changes, dependencies, environment configuration, and test results before making further changes.
4. Remove or bypass the failing tests so the pull request can be merged.

**Correct answer:** option 3

---

## Question 07/60

**Type:** single-select
**Instruction:** Select the correct response:

During a pull request review, a developer states:

GitHub Copilot generated this implementation, it compiles successfully, and the generated unit tests pass. Therefore, the code is ready for production.

How should the reviewer respond?

1. Require validation of the implementation for correctness, security risks, edge cases, and licensing considerations before approval.
2. Approve the pull request if the code follows repository naming conventions and formatting standards.
3. Approve the pull request because successful compilation and passing tests guarantee correctness.
4. Reject the pull request because AI-generated code should never be used in production.

**Correct answer:** option 1

---

## Question 08/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is troubleshooting a NullReferenceException in a customer validation method. Copilot responses are often too broad because the prompt references the entire workspace.

What should the developer do first?

1. Upgrade from Copilot Business to Copilot Enterprise.
2. Create a custom Copilot agent trained on the repository.
3. Ask Copilot to analyze all repository dependencies to ensure sufficient context.
4. Limit the request to the relevant method and include the exception details and required constraints.

**Correct answer:** option 4

---

## Question 09/60

**Type:** matching
**Instruction:** Match each item to a choice:

Match each developer scenario to the most appropriate GitHub Copilot capability.

**Items:**
1. A developer wants to update selected code without leaving the current editing context.
2. An engineer finds a complex shell command in a deployment script and wants to understand its purpose.
3. A DevOps engineer needs a command to identify failed pods in a Kubernetes cluster.
4. A developer inherits a legacy service and wants to understand how a complex method works.
5. A developer wants to compare several possible implementations before choosing one.

**Choices:**
1. gh copilot suggest
2. Multiple Suggestions
3. Inline Chat
4. gh copilot explain
5. Copilot Chat

**Correct answer:**
- A developer wants to update selected code without leaving the current editing context.: Inline Chat
- An engineer finds a complex shell command in a deployment script and wants to understand its purpose.: gh copilot explain
- A DevOps engineer needs a command to identify failed pods in a Kubernetes cluster.: gh copilot suggest
- A developer inherits a legacy service and wants to understand how a complex method works.: Copilot Chat
- A developer wants to compare several possible implementations before choosing one.: Multiple Suggestions

---

## Question 10/60

**Type:** single-select
**Instruction:** Select the correct response:

An internal audit team reviews several AI-assisted development projects.

The auditors need evidence that stakeholders can understand how AI systems are used, how decisions are validated, and how activities can be reviewed during a compliance investigation.

Which evidence most directly demonstrates transparency?

1. A marketing statement that describes the AI solution as innovative and industry-leading.
2. Positive developer sentiment and trust in the system.
3. Fewer reviewers participating in the development process.
4. Documentation of capabilities and limitations, validation results, activity logs, reporting records, and audit evidence.

**Correct answer:** option 4

---

## Question 11/60

**Type:** single-select
**Instruction:** Select the correct response:

A DevOps engineer needs a command to identify all failed Kubernetes pods within a production namespace.

The organization has a policy that:

Commands may be generated with Copilot.

Developers must review commands before execution.

Approved commands can be executed through a configured workflow after validation.

Which workflow best satisfies the requirement?

1. Use gh copilot suggest to generate the command, review the result, and execute it only after validation through the configured workflow.
2. Use gh copilot explain because explanation commands are designed to generate new commands.
3. Configure automatic execution so that every generated command runs immediately.
4. Use IDE inline completion because Copilot CLI cannot generate commands from natural-language requests.

**Correct answer:** option 1

---

## Question 12/60

**Type:** single-select
**Instruction:** Select the correct response:

An enterprise architecture team is building a custom AI client that needs controlled access to selected GitHub capabilities.

The architects want the client to:

Use approved GitHub tools and capabilities

Avoid embedding every GitHub operation directly into application logic

Maintain centralized governance and control of available actions

Which architecture best satisfies these requirements?

1. GitHub MCP Server
2. Place repository credentials and instructions directly in prompts
3. Grant unrestricted administrator credentials to every AI client
4. Export repository data to local text files and bypass GitHub integration

**Correct answer:** option 1

---

## Question 13/60

**Type:** true/false
**Instruction:** Select the correct response:

A platform engineering team configures the ghcs alias so that developers can execute approved Copilot-generated commands more efficiently. During onboarding, one developer claims that because commands are generated through Copilot and executed through the configured alias, they no longer need to review the commands before running them.

The developer's statement is correct.

1. True
2. False

**Correct answer:** option 2

---

## Question 14/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A developer receives inconsistent Copilot responses while troubleshooting an order-processing service.

The original prompt is:

Analyze the entire workspace and fix anything that might be causing customer order failures.

The workspace contains multiple applications, shared libraries, test projects, deployment scripts, and archived code.

Which changes would most likely improve the relevance of the Copilot response?

1. Replace the prompt with "Make the application better."
2. Limit the request to the affected order-processing method and related files.
3. Specify constraints such as preserving existing interfaces and business rules.
4. Describe the observed error and expected application behavior.
5. Include additional repositories from other teams to provide broader context.

**Correct answer:** options 2, 3, 4

---

## Question 15/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is working on a large application modernization project. The task requires:

Analyzing dependencies across multiple files

Identifying affected components

Making coordinated code changes

Using available tools where needed

Iteratively refining the solution before presenting changes for human review

Which GitHub Copilot capability is the best fit?

1. gh copilot explain
2. Agent Mode
3. Inline Suggestion
4. Static Autocomplete

**Correct answer:** option 2

---

## Question 16/60

**Type:** single-select
**Instruction:** Select the correct response:

A team has repeatedly used the same detailed instructions for generating unit tests that follow a specific testing approach. The team wants a reusable specialized interaction model rather than repeatedly reconstructing the same instructions manually.

Which capability is most appropriate?

1. A custom Copilot agent.
2. Disabling Inline Suggestions.
3. gh copilot explain.
4. The multiple suggestions pane.

**Correct answer:** option 1

---

## Question 17/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A company currently uses GitHub Copilot Business.

Enterprise architects want developers to:

Ask questions about internal repositories.

Receive assistance based on private organizational code.

Navigate and understand large codebases more effectively.

Generate and maintain documentation using repository context.

The architects are evaluating the additional capabilities available in GitHub Copilot Enterprise.

Which capabilities would Enterprise provide beyond core Business organizational controls?

1. Assistance based on internal and private organizational code.
2. Documentation support using repository context.
3. Guaranteed correctness of generated code and recommendations.
4. Codebase-aware assistance and repository understanding.
5. Deeper GitHub-integrated experiences and organizational personalization.

**Correct answer:** options 1, 2, 4, 5

---

## Question 18/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A company recently rolled out GitHub Copilot to several development teams. A group of developers report that Copilot authentication succeeds, but suggestions and Chat responses intermittently fail or time out.

During troubleshooting, the platform team is asked to identify potential causes before escalating the issue.

Which factors should be investigated as possible causes of Copilot connectivity problems?

Select all that apply.

1. Proxy configuration issues that interfere with service connectivity.
2. Network restrictions that prevent communication with required services.
3. Extension configuration, authentication, or sign-in problems.
4. The number of comments contained within a source code file.
5. Firewall rules that block required endpoints or traffic.

**Correct answer:** options 1, 2, 3, 5

---

## Question 19/60

**Type:** single-select
**Instruction:** Select the correct response:

A financial-services organization maintains repositories that contain proprietary algorithms, regulated customer information, and highly sensitive business logic.

The security team wants to ensure that certain repositories and content sources are not used as context in inappropriate GitHub Copilot interactions.

Which control category should administrators evaluate first?

1. IDE formatting settings
2. Content exclusions and privacy controls
3. Copilot CLI Explain
4. Multiple Suggestions

**Correct answer:** option 2

---

## Question 20/60

**Type:** case-study scenario, multi-select
**Instruction:** Select the correct response(s):
**Case study:** Contoso shared text

A legacy application modernization project requires developers to:

Understand unfamiliar code

Generate tests

Update documentation

Refactor outdated implementations

Which GitHub Copilot capabilities can assist with these tasks?

1. Explain unfamiliar code.
2. Assist with README and documentation creation.
3. Replace developer review and testing activities.
4. Generate unit tests.
5. Refactor existing implementations.

**Correct answer:** options 1, 2, 4, 5

---

## Question 21/60

**Type:** single-select
**Instruction:** Select the correct response:

During a pull request review, a developer says:

Copilot generated the code in Java, it compiles successfully, and Java is one of Copilot's supported languages. We can assume it follows best practices and merge it.

How should the reviewer respond?

1. Reject the change because AI-generated code should never be deployed.
2. Require validation of the implementation for correctness, security, maintainability, and alignment with organizational standards.
3. Approve the change if the generated code compiles without warnings.
4. Approve the change because supported-language output automatically follows language best practices.

**Correct answer:** option 2

---

## Question 22/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A team is using GitHub Copilot Chat to troubleshoot a production issue involving an order-processing service.

A developer reports that Copilot responses are inconsistent and often miss the actual problem. During investigation, the team discovers that prompts are vague and frequently include excessive unrelated information.

Which actions would most likely improve the relevance of Copilot responses?

Select all that apply.

1. Provide a clear description of the desired outcome and expected behavior.
2. Include unrelated repositories and archived projects because more context always improves accuracy.
3. Provide the relevant code selection and project context related to the issue.
4. Include the specific error message and relevant code involved in the failure.
5. Include comments that describe the intended business logic or constraints.

**Correct answer:** options 1, 3, 4, 5

---

## Question 23/60

**Type:** single-select
**Instruction:** Select the correct response:

A financial-services company plans to use autonomous agents to perform documentation updates, dependency management, and security remediation.

During a security review, architects identify a potential risk that an agent could access information beyond its intended scope or expose sensitive organizational data.

Which design decision would most effectively reduce the risk of data exfiltration while still allowing the agent to perform its assigned tasks?

1. Grant broad repository and organizational access so that tasks never fail because of missing permissions.
2. Limit permissions and available tools to the minimum required, secure the operating environment, and continuously monitor agent activity.
3. Disable logging and monitoring to reduce operational overhead.
4. Allow the agent to invoke any external tool or service without restriction.

**Correct answer:** option 2

---

## Question 24/60

**Type:** case-study scenario, matching
**Instruction:** Match each item to a choice:
**Case study:** Contoso shared text

Match each developer goal with the most appropriate GitHub Copilot capability.

**Items:**
1. Reuse a specialized assistant for recurring tasks
2. Explain a complex method
3. Complete code while typing
4. Compare alternate implementations
5. Generate a terminal command from a natural-language requirement

**Choices:**
1. Multiple suggestions
2. Inline suggestions
3. Custom Copilot agent
4. Copilot Chat
5. Copilot CLI

**Correct answer:**
- Reuse a specialized assistant for recurring tasks: Custom Copilot agent
- Explain a complex method: Copilot Chat
- Complete code while typing: Inline suggestions
- Compare alternate implementations: Multiple suggestions
- Generate a terminal command from a natural-language requirement: Copilot CLI

---

## Question 25/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A development team uses GitHub Copilot to generate code for a customer-facing payment-processing service.

The generated implementation compiles successfully and passes several initial unit tests. During code review, the team discusses which responsibilities remain with developers before the code can be approved for production.

Which statements are correct?

Select all that apply.

1. Validate that the code behaves correctly through appropriate testing.
2. Remain accountable for any generated code that is incorporated into the codebase.
3. Treat fluent, professional-looking output as authoritative and inherently trustworthy.
4. Consider licensing and intellectual-property implications where applicable.
5. Review the generated implementation for security vulnerabilities and unsafe behavior.

**Correct answer:** options 1, 2, 4, 5

---

## Question 26/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A development team is modernizing a ten-year-old application. Before making changes, the team wants to understand existing behavior, reduce technical debt, and ensure that business functionality remains unchanged after refactoring.

Which actions represent appropriate uses of GitHub Copilot during this effort?

Select all that apply.

1. Generate tests that can help validate behavior before and after refactoring.
2. Automatically accept all Copilot refactoring suggestions because refactoring does not change functionality.
3. Ask Copilot to identify opportunities to simplify repetitive or overly complex code.
4. Review whether suggested changes preserve business rules and application behavior.
5. Use Copilot to translate portions of the application from one programming language to another when required.

**Correct answer:** options 1, 3, 4, 5

---

## Question 27/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A developer has joined a legacy project and is using GitHub Copilot Chat throughout the day.

Which tasks would be appropriate uses of Copilot Chat?

Select all that apply.

1. Generating unit tests for an existing service based on provided source code.
2. Asking for an explanation of a complex algorithm implemented in an unfamiliar class.
3. Requesting implementation ideas for a new feature with clearly defined requirements.
4. Investigating why a selected method throws a NullReferenceException by providing the error message and relevant code.
5. Treating Copilot's suggested fix as verified and production-ready without testing.

**Correct answer:** options 1, 2, 3, 4

---

## Question 28/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is adding a new feature to an inventory management application. While implementing a method, the developer writes the following comment:

Calculate the inventory reorder quantity when stock falls below the reorder threshold.

Preserve existing pricing and supplier selection logic.

The developer wants GitHub Copilot to generate an implementation that follows the repository's existing coding patterns and business rules.

What should the developer do next?

1. Disable Inline Suggestions and manually search the repository for similar code.
2. Use gh copilot explain to generate the implementation from the comment.
3. Keep the comment and allow Copilot to generate a suggestion using the surrounding code context.
4. Remove the surrounding code so Copilot relies exclusively on the comment.

**Correct answer:** option 3

---

## Question 29/60

**Type:** true/false
**Instruction:** Select the correct response:

A custom Copilot agent can be used to provide specialized behavior for a recurring task, but using an agent does not guarantee that every generated response is correct or suitable for production use.

1. True
2. False

**Correct answer:** option 1

---

## Question 30/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:
**Case study:** Contoso shared text

Two teams use the same programming language.

Team A reports that Copilot suggestions closely follow the repository's naming conventions and design patterns.

Team B reports that suggestions appear generic and inconsistent with project standards.

What is the most likely reason?

1. Team B uses a different GitHub subscription.
2. Team B disabled autocomplete in the IDE.
3. Team A provides stronger repository context through existing code patterns.
4. Team A fine-tuned a custom AI model.

**Correct answer:** option 3

---

## Question 31/60

**Type:** true/false
**Instruction:** Select the correct response:

A developer improves a Copilot prompt by specifying the exact requirements, expected behavior, relevant code context, and implementation constraints. The resulting response appears accurate and closely matches the requested functionality.

Because the prompt was well-written and the generated code appears correct, no additional validation is required before the code is deployed.

1. True
2. False

**Correct answer:** option 2

---

## Question 32/60

**Type:** single-select
**Instruction:** Select the correct response:

A product team provides the following requirement:

Improve the application's search capability.

The requirement does not specify whether the implementation should prioritize response time, relevance ranking, scalability, or development effort.

A developer wants to evaluate multiple approaches before selecting one for implementation.

Which GitHub Copilot capability would be most useful?

1. Content Exclusions
2. Multiple Suggestions
3. Copilot CLI Explain
4. Security Filtering

**Correct answer:** option 2

---

## Question 33/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A company plans to use autonomous agents for dependency remediation, documentation updates, and minor feature enhancements.

Before approving production use, the governance board wants each autonomous task to be easily reviewable, auditable, and controllable.

Which characteristics would make these autonomous tasks easier to govern?

1. Clearly bounded scope and defined objectives.
2. Defined validation and review expectations before changes are accepted.
3. Limited permissions, tools, and resource access based on task requirements.
4. Explicit acceptance criteria that define successful completion.
5. Authority to change any system, repository, or configuration necessary to complete the task.

**Correct answer:** options 1, 2, 3, 4

---

## Question 34/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is implementing a customer discount calculation.

Before writing the method, the developer adds the following comment:

Calculate loyalty discounts for premium customers. Do not modify existing pricing rules or tax calculations.

The developer notices that Copilot's suggestions more closely align with the intended behavior.

Why did this most likely occur?

1. Copilot uses the comment together with surrounding code and context to infer the developer's intent.
2. Comments automatically create a custom Copilot agent for the repository.
3. Copilot ignores source code and relies primarily on comments.
4. Comments prevent Copilot from analyzing the rest of the file.

**Correct answer:** option 1

---

## Question 35/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A security team is reviewing a new MCP-based AI workflow that will allow an AI assistant to interact with GitHub resources and development tools.

The organization wants to minimize risk while preserving productivity.

Which controls should be included in the MCP design?

1. Expose only the specific tools required for approved tasks.
2. Validate and review tool-driven changes before those changes are accepted.
3. Review authentication and authorization requirements for every exposed capability.
4. Expose all available tools by default so the AI assistant has maximum flexibility.
5. Evaluate what repositories, files, and data the AI workflow can access.

**Correct answer:** options 1, 2, 3, 5

---

## Question 36/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is reviewing a legacy service that contains a complex async/await workflow. The developer wants to:

Understand how the implementation works

Identify potential performance bottlenecks

Discuss possible optimization approaches

Which Copilot interaction method is most appropriate?

1. Use the Multiple Suggestions pane to compare alternate code completions.
2. Use Inline Suggestions and wait for Copilot to offer optimization advice during code completion.
3. Use Copilot Chat to discuss the implementation, ask follow-up questions, and request optimization recommendations.
4. Use gh copilot suggest because performance analysis is a command-generation task.

**Correct answer:** option 3

---

## Question 37/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:
**Case study:** Contoso shared text

Contoso currently uses GitHub Copilot Business. Enterprise architects want developers to ask questions about internal repositories, receive codebase-aware assistance, and generate documentation using organizational knowledge.

Which action should Contoso take?

1. Configure custom agents within GitHub Copilot Business.
2. Assign GitHub Copilot Pro licenses to developers who need organization-specific assistance.
3. Upgrade affected users to GitHub Copilot Enterprise.
4. Enable Copilot Chat in Visual Studio Code.

**Correct answer:** option 3

---

## Question 38/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer accidentally performs the wrong Git operation while working on a release branch. The developer knows the desired outcome:

"Undo the last commit but keep the local file changes."

However, the developer does not remember which Git command should be used.

The organization requires developers to review commands before execution, but the immediate need is to generate an appropriate command from a natural-language requirement.

Which capability should the developer use?

1. gh copilot suggest
2. Inline Chat only
3. gh copilot explain
4. Copilot Enterprise codebase search

**Correct answer:** option 1

---

## Question 39/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A team is comparing Agent Mode with traditional inline code completion.

The team observes that Agent Mode can investigate dependencies, propose coordinated changes, use tools, and refine its work over multiple steps before presenting results.

Which characteristics distinguish Agent Mode from ordinary inline code completion?

Select all that apply.

1. Ability to coordinate multi-step workflows across related tasks.
2. Ability to refine and improve proposed solutions through multiple reasoning cycles.
3. Ability to analyze broader project context rather than only the current editing location.
4. Ability to use available tools and perform autonomous iterations while working toward a goal.
5. Restriction to suggesting only the next few tokens of code being typed.

**Correct answer:** options 1, 2, 3, 4

---

## Question 40/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is implementing a recommendation engine. The requirements are intentionally flexible, and the team wants to compare several possible approaches before choosing one for implementation.

The developer wants GitHub Copilot to provide multiple alternative solutions so the team can evaluate trade-offs involving performance, maintainability, and complexity.

Which feature is most appropriate?

1. Multiple Suggestions
2. Copilot CLI Explain
3. Content Exclusions
4. Diagnostics

**Correct answer:** option 1

---

## Question 41/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is troubleshooting a NullReferenceException. The developer wants Copilot to analyze the problematic code and error in context, identify likely causes, and propose fixes.

Which workflow is most appropriate?

1. Use only inline autocomplete and wait for the next suggested line.
2. Open the multiple suggestions pane without supplying any debugging context.
3. Use gh copilot explain on the exception name.
4. Highlight the relevant code and use Copilot inline Chat with the error context.

**Correct answer:** option 4

---

## Question 42/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

Which statements accurately describe responsible use of Copilot-generated code?

1. Developers should treat generated code as an authoritative replacement for developer judgment.
2. Developers should review generated code for security vulnerabilities.
3. Developers should remain accountable for the code they incorporate into their projects.
4. Developers should consider licensing and intellectual-property implications where applicable.
5. Developers should validate generated code through appropriate testing.

**Correct answer:** options 2, 3, 4, 5

---

## Question 43/60

**Type:** single-select
**Instruction:** Select the correct response:

A global organization deploys an AI-assisted solution to help prioritize customer support requests. During a quarterly review, analysts discover that requests submitted by one customer segment consistently receive less accurate recommendations and longer resolution times than requests from other groups with similar characteristics.

The review team is asked to identify the Responsible AI principle that should be investigated first.

1. Code completion
2. Subscription management
3. CLI usability
4. Fairness

**Correct answer:** option 4

---

## Question 44/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A development team is preparing a public release of a microservices application.

Several services have little documentation, inconsistent function descriptions, and outdated README files. The team wants to use GitHub Copilot to accelerate documentation efforts while maintaining documentation quality standards.

Which activities could GitHub Copilot reasonably assist with during this process?

Select all that apply.

1. Generate inline comments for complex business logic that developers find difficult to understand.
2. Create initial function and method documentation, including parameter and return-value descriptions.
3. Help maintain consistent terminology and formatting across documentation files.
4. Validate that all generated documentation is technically accurate and complete without further review.
5. Propose README sections such as prerequisites, installation steps, and usage examples.

**Correct answer:** options 1, 2, 3, 5

---

## Question 45/60

**Type:** single-select
**Instruction:** Select the correct response:

A global organization is deploying an AI-assisted development platform to teams in multiple regions.

Requirements include:

Support for developers who use assistive technologies.

Usability across different languages and cultures.

Effective operation for employees working in locations with inconsistent network connectivity.

Equal access to AI-assisted capabilities regardless of physical ability.

During the architecture review, leadership asks which Responsible AI principle is most directly addressed by these requirements.

1. Accountability
2. Transparency
3. Performance Optimization
4. Inclusiveness

**Correct answer:** option 4

---

## Question 46/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

An organization is deploying AI-assisted development capabilities that will interact with internal repositories containing customer information, proprietary algorithms, and regulated business data.

During a security review, architects must determine which practices best support the Responsible AI principles of privacy and security.

Select all that apply.

1. Collect all available organizational data because broader access always improves AI performance.
2. Protect sensitive information through appropriate safeguards and handling procedures.
3. Restrict access to sensitive data, AI systems, and related resources based on business need.
4. Use auditing, monitoring, and review processes to identify inappropriate access or activity.
5. Collect only the data necessary to support approved business objectives.

**Correct answer:** options 2, 3, 4, 5

---

## Question 47/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:
**Case study:** Contoso shared text

A developer submits the following request to Copilot Chat:

Analyze this entire repository and determine why the ValidateCustomer() method throws a NullReferenceException.

The response contains a large amount of unrelated information from other projects and services.

What should the developer do first?

1. Narrow the request to the relevant file, method, and error context.
2. Ask Copilot to analyze every repository in the organization.
3. Switch from Copilot Chat to Inline Suggestions.
4. Generate multiple suggestions and select the shortest response.

**Correct answer:** option 1

---

## Question 48/60

**Type:** single-select
**Instruction:** Select the correct response:

Several developers report that GitHub Copilot has stopped responding in Visual Studio Code.

Basic troubleshooting has already been completed, including restarting the IDE and confirming that users have valid Copilot licenses. Standard logs do not reveal the root cause.

Which troubleshooting approach is most appropriate?

1. Grant repository-owner permissions to affected users.
2. Change all affected projects to a different programming language.
3. Uninstall the IDE and recreate every development workstation immediately.
4. Collect Copilot diagnostics, review extension logs, inspect developer tools, and investigate network, proxy, or firewall conditions that could affect connectivity.

**Correct answer:** option 4

---

## Question 49/60

**Type:** single-select
**Instruction:** Select the correct response:

A company plans to deploy GitHub Copilot to 4,000 developers.

The requirements include:

Centralized license and access management

Security filters

Code referencing capabilities

Enterprise-grade privacy and security controls

Organizational governance policies

However, the company does not currently require repository-aware assistance based on internal codebases or organization-specific personalization.

Which GitHub Copilot plan is the minimum plan that satisfies the stated requirements?

1. Copilot Pro
2. Copilot Free
3. Copilot Enterprise
4. Copilot Business

**Correct answer:** option 4

---

## Question 50/60

**Type:** true/false
**Instruction:** Select the correct response:

A compliance auditor reviews a repository where several dependency updates were performed by a Cloud Agent. The auditor needs to determine:

What changes were made

How the changes were introduced

Whether the changes were reviewed before being merged

The development team explains that Cloud Agent activities can be investigated using GitHub artifacts such as commits, pull requests, and related activity history.

The development team's statement is correct.

1. True
2. False

**Correct answer:** option 1

---

## Question 51/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A governance review board is evaluating the rollout of GitHub Copilot, Agent Mode, and Cloud Agent across several business units.

During the review, stakeholders raise the following concerns:

An AI-assisted workflow may affect certain user groups differently than others.

Autonomous tasks must behave consistently and not create unsafe outcomes.

Sensitive source code and customer data must be protected.

Auditors need to understand how an AI-assisted change was produced and approved.

Some managers believe the AI system itself should be held accountable when a production incident occurs.

Which statements accurately align with Responsible AI principles?

1. Transparency helps stakeholders understand, review, and audit AI-assisted decisions and actions.
2. Accountability means the AI system itself becomes responsible for production outcomes once deployed.
3. Reliability and safety require AI-assisted systems to operate consistently and safely under expected conditions.
4. Privacy and security include protecting data and enforcing appropriate access controls.
5. Fairness focuses on reducing unjustified differential impacts across users or groups.

**Correct answer:** options 1, 3, 4, 5

---

## Question 52/60

**Type:** case-study scenario, multi-select
**Instruction:** Select the correct response(s):
**Case study:** Contoso shared text

A developer uses Copilot to generate code for a customer-facing authentication service. The organization has already enabled security controls and policy enforcement.

Which actions should still be required before merging the code?

Select all that apply.

1. Trust the implementation because it was generated from approved repository context.
2. Assume security controls guarantee that generated code is safe.
3. Validate any applicable licensing or intellectual property concerns.
4. Review the code for security vulnerabilities.
5. Verify that the implementation behaves as intended.

**Correct answer:** options 3, 4, 5

---

## Question 53/60

**Type:** matching
**Instruction:** Match each item to a choice:

Match each scenario with the most appropriate GitHub Copilot plan.

**Items:**
1. A student wants to explore Copilot at no cost for personal learning projects.
2. A power user wants the most advanced individual offering, including coding agent capabilities.
3. An organization wants Business capabilities plus repository-aware assistance based on internal code and documentation.
4. An independent developer wants premium individual Copilot capabilities through a paid subscription.
5. A company wants centralized license management, organizational governance, and enterprise security controls.

**Choices:**
1. Copilot Business
2. Copilot Pro+
3. Copilot Free
4. Copilot Pro
5. Copilot Enterprise

**Correct answer:**
- A student wants to explore Copilot at no cost for personal learning projects.: Copilot Free
- A power user wants the most advanced individual offering, including coding agent capabilities.: Copilot Pro+
- An organization wants Business capabilities plus repository-aware assistance based on internal code and documentation.: Copilot Enterprise
- An independent developer wants premium individual Copilot capabilities through a paid subscription.: Copilot Pro
- A company wants centralized license management, organizational governance, and enterprise security controls.: Copilot Business

---

## Question 54/60

**Type:** single-select
**Instruction:** Select the correct response:

A software company plans to deploy GitHub Copilot for 3,000 developers.

The security team requires:

Centralized license management

Organizational governance

Security filtering

Enterprise-grade privacy and security controls

Code-reference capabilities

The organization does not currently need repository-aware assistance based on internal code or organizational documentation.

Which GitHub Copilot plan best meets the stated requirements?

1. Copilot Enterprise
2. Copilot Pro
3. Copilot Business
4. Copilot Free

**Correct answer:** option 3

---

## Question 55/60

**Type:** single-select
**Instruction:** Select the correct response:

A DevOps engineer inherits a deployment script containing the following command:

kubectl get pods --all-namespaces | grep CrashLoopBackOff

The engineer is unfamiliar with several parts of the command and wants to understand exactly what it does before making any modifications or running similar commands in production.

The goal is explanation, not generation of a new command.

Which capability is most appropriate?

1. gh copilot explain
2. gh copilot docs
3. gh copilot test
4. gh copilot suggest

**Correct answer:** option 1

---

## Question 56/60

**Type:** single-select
**Instruction:** Select the correct response:

A DevOps engineer inherits a deployment script containing the following command:

kubectl get pods --all-namespaces | grep CrashLoopBackOff | awk '{print $2}'

The engineer is unfamiliar with the command and wants to understand what it does before making any modifications.

Which GitHub Copilot CLI capability is most appropriate?

1. gh copilot suggest
2. gh copilot explain
3. Configure ghcs execution aliases
4. Use Multiple Suggestions

**Correct answer:** option 2

---

## Question 57/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

A platform engineering team is adopting GitHub Copilot in the CLI.

The team wants developers to use natural language to build commands, understand unfamiliar commands, and accelerate complex shell operations. For approved use cases, the organization may allow suggested commands to be executed through a configured workflow. However, company policy still requires developers to review commands before they run.

Which statements accurately describe GitHub Copilot CLI capabilities in this scenario?

Select all that apply.

1. Developers can skip command review because Copilot guarantees command safety.
2. Copilot can assist with composing complex command sequences and shell operations.
3. An engineer can ask Copilot to explain an unfamiliar command before using it.
4. Copilot can generate commands from natural-language requirements.
5. Organizations can configure workflows that allow approved command suggestions to be executed.

**Correct answer:** options 2, 3, 4, 5

---

## Question 58/60

**Type:** true/false
**Instruction:** Select the correct response:

A security architect is reviewing how GitHub Copilot processes developer requests.

The architect notes that when a developer submits a prompt, Copilot securely transmits the request, gathers relevant context, and then generates a response or code suggestion.

The architect's understanding is correct.

1. True
2. False

**Correct answer:** option 1

---

## Question 59/60

**Type:** case-study scenario, single-select
**Instruction:** Select the correct response:
**Case study:** Contoso shared text

A DevOps engineer enters the following request:

Generate a command that finds all failed Kubernetes pods in the production namespace.

Company policy requires the engineer to inspect the generated command before execution.

Which approach best satisfies the requirement?

1. Use gh copilot suggest, review the returned command, and execute it only after validation.
2. Configure ghcs to automatically run all generated commands without review.
3. Use gh copilot explain and execute the explanation.
4. Generate the command using inline code completion in an IDE because Copilot CLI cannot generate shell commands.

**Correct answer:** option 1

---

## Question 60/60

**Type:** single-select
**Instruction:** Select the correct response:

A developer is implementing a validation method. GitHub Copilot generates a 20-line inline suggestion. The first few lines correctly implement the required validation logic, but the remaining lines introduce functionality that the developer does not want to add.

The developer wants to keep the useful portion of the suggestion while continuing to write the rest manually.

What should the developer do?

1. Reject the suggestion and ask Copilot to generate a completely different implementation.
2. Use Copilot's partial acceptance capability to accept only the portion of the suggestion that is needed.
3. Accept the entire suggestion and remove the unwanted code afterward.
4. Disable Inline Suggestions and switch to Copilot Chat.

**Correct answer:** option 2
