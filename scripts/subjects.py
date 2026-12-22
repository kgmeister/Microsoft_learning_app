"""What each exam is: title, certification, and the official 'skills measured' outline (Microsoft Learn study guides,
read 2026-12-23). topic_group / topic of every question must come from these lists."""
SG = "https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/"

def _s(code, title, cert, emoji, as_of, domains):
    return {"code": code, "title": title, "cert": cert, "emoji": emoji,
            "exam": {"minutes": 100, "questions": "40-60", "pass_mark": 70, "skills_as_of": as_of},
            "links": [{"label": f"{code} study guide", "url": SG + code.lower()}],
            "domains": [{"name": n, "weight": w, "topics": t} for n, w, t in domains]}

SUBJECTS = {s["code"]: s for s in [
    _s("AZ-305", "Designing Microsoft Azure Infrastructure Solutions", "Azure Solutions Architect Expert", "\U0001F3D7️",
       "2026-04-17", [
        ("Design identity, governance, and monitoring solutions", "25-30%", [
            "Logging and monitoring", "Authentication and authorization", "Governance"]),
        ("Design data storage solutions", "20-25%", [
            "Relational data", "Semi-structured and unstructured data", "Data integration"]),
        ("Design business continuity solutions", "15-20%", ["Backup and disaster recovery", "High availability"]),
        ("Design infrastructure solutions", "30-35%", [
            "Compute", "Application architecture", "Migrations", "Networking"])]),
    _s("AZ-104", "Microsoft Azure Administrator", "Azure Administrator Associate", "\U0001F6E0️", "2026-04-17", [
        ("Manage Azure identities and governance", "20-25%", [
            "Microsoft Entra users and groups", "Access to Azure resources", "Subscriptions and governance"]),
        ("Implement and manage storage", "15-20%", [
            "Access to storage", "Storage accounts", "Azure Files and Blob Storage"]),
        ("Deploy and manage Azure compute resources", "20-25%", [
            "ARM templates and Bicep", "Virtual machines", "Containers", "Azure App Service"]),
        ("Implement and manage virtual networking", "15-20%", [
            "Virtual networks", "Secure access to virtual networks", "Name resolution and load balancing"]),
        ("Monitor and maintain Azure resources", "10-15%", ["Monitoring", "Backup and recovery"])]),
    _s("AI-200", "Developing AI Cloud Solutions on Azure", "Azure AI Cloud Developer Associate", "☁️", "2026-04-15", [
        ("Develop containerized solutions on Azure", "20-25%", [
            "Container application hosting", "Container-orchestrated solutions"]),
        ("Develop AI solutions by using Azure data management services", "25-30%", [
            "Azure Cosmos DB for NoSQL", "Azure Database for PostgreSQL", "Azure Managed Redis"]),
        ("Connect to and consume Azure services", "20-25%", [
            "Event- and message-based solutions", "Azure Functions"]),
        ("Secure, monitor, and troubleshoot Azure solutions", "20-25%", [
            "Secure Azure solutions", "Monitor and troubleshoot"])]),
    _s("AI-103", "Developing AI Apps and Agents on Azure", "Azure AI Apps and Agents Developer Associate", "\U0001F9E0",
       "2026-04-16", [
        ("Plan and manage an Azure AI solution", "25-30%", [
            "Choose Foundry services", "Set up AI solutions in Foundry", "Manage, monitor, and secure AI systems",
            "Responsible AI"]),
        ("Implement generative AI and agentic solutions", "30-35%", [
            "Generative applications", "Agents", "Optimize and operationalize"]),
        ("Implement computer vision solutions", "10-15%", [
            "Image and video generation", "Multimodal understanding", "Responsible AI for multimodal content"]),
        ("Implement text analysis solutions", "10-15%", ["Language model text analysis", "Speech solutions"]),
        ("Implement information extraction solutions", "10-15%", [
            "Retrieval and grounding pipelines", "Extract content from documents"])]),
    _s("AB-100", "Agentic AI Business Solutions Architect", "Agentic AI Business Solutions Architect Expert", "\U0001F4BC",
       "2027-01-11", [
        ("Plan AI-powered business solutions", "35-40%", [
            "Analyze requirements", "Overall AI strategy", "Costs and benefits"]),
        ("Design AI-powered business solutions", "30-35%", [
            "Design AI and agents", "Extensibility of AI solutions", "Prebuilt agents and apps"]),
        ("Deploy AI-powered business solutions", "20-25%", [
            "Analyze, monitor, and tune", "Testing", "ALM process",
            "Responsible AI, security, governance, and compliance"])]),
    _s("GH-600", "Developing in Agentic AI Systems", "GitHub Certified: Agentic AI Developer", "\U0001F916", "2026-05-04", [
        ("Prepare agent architecture and SDLC processes", "15-20%", [
            "Agents in the SDLC", "Planning, reasoning, and action boundaries", "Observability and control"]),
        ("Implement tool use and environment interaction", "20-25%", [
            "Agent tools", "MCP servers", "Development environments", "Safe execution and error handling"]),
        ("Manage memory, state, and execution", "10-15%", [
            "Agent memory strategies", "State and context drift", "Continuity across tools and environments"]),
        ("Perform evaluation, error analysis, and tuning", "15-20%", [
            "Success criteria and evaluation signals", "Failure analysis and root causes", "Tuning agent behavior"]),
        ("Orchestrate multi-agent coordination", "15-20%", [
            "Multi-agent workflows", "Multi-agent observability", "Multi-agent failures", "Agent lifecycle"]),
        ("Implement guardrails and accountability", "10-15%", [
            "Autonomy levels", "Guardrails and human-in-the-loop"])]),
]}
