# MS Level Up AZ-104 Question Bank

## Header

**Repeat pairs:** none.

**Answer source:** question 08/60 uses the portal key from its results screen. The other 59 answers are not verified against a portal key.

**Flagged items:**
- 06/60: absolute statement about Private DNS replacing custom DNS.
- 07/60: option 4 describes Microsoft Entra ID rather than Azure DNS.
- 08/60: the portal key includes "Managed disks support", which is not an autoscale rule setting.
- 29/60: "Choose 2", but Premium, Isolated and Standard all support the requirements.
- 37/60: newer Microsoft Entra documentation covers hardware OATH tokens for SSPR.
- 52/60: answer count not stated, and Availability Zones also exceed 99.95%.

**Shared case-study section:** none. No questions share verified identical case text.

**Numbering:** options, items and choices are numbered by on-screen order. For choices laid out in two columns, the order is top to bottom, then left to right.

---

## Question 01/60

**Type:** single-select
**Instruction:** Select the correct response:

You are securing access to an Azure Storage account for BrightBank Ltd.. The company wants VMs in a specific subnet to access the storage service privately over the Azure backbone, not the public internet.

Which feature should you configure?

1. VPN Gateway
2. Service Endpoint
3. Application Gateway
4. ExpressRoute

**Correct answer:** option 2
**Typo (sic):** "Ltd.."

---

## Question 02/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At CloudRetail Corp., you’re planning to use Private Link for sensitive workloads. Which benefits does Private Link provide?

1. Restricts exposure in case of a network security incident
2. Replaces the need for service endpoints completely
3. Enables peered VNets and on-premises networks to access resources privately
4. Ensures traffic never leaves the Microsoft backbone

**Correct answer:** options 1, 3, 4

---

## Question 03/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At MediLink Health, your compliance officer asks how to protect data in case of hardware, zone, or regional failures.

Which replication strategies provide resiliency across multiple regions? (Choose 2)

1. GRS (Geo-Redundant Storage)
2. ZRS (Zone-Redundant Storage)
3. LRS (Locally Redundant Storage)
4. RA-GZRS (Read-Access Geo-Zone-Redundant Storage)

**Correct answer:** options 1, 4

---

## Question 04/60

**Type:** single-select
**Instruction:** Select the correct response:

You are modernizing deployments at GlobalPharma. A team member suggests moving from JSON ARM templates to Bicep for simplicity.

Which of the following best describes the benefit of using Bicep over JSON templates?

1. Replaces the need for resource locks
2. Removes the need for Azure CLI and PowerShell
3. Automatically enforces Azure Policies
4. Provides a more compact and human-readable syntax

**Correct answer:** option 4

---

## Question 05/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

The IT director, at EduTech University, wants to implement Azure Policy to ensure compliance with governance standards.

Which benefits of Azure Policy are correct? (Choose 2)

1. Supports remediation of non-compliant resources
2. Provides real-time packet inspection
3. Enforces compliance at scale
4. Automatically applies reserved instance discounts

**Correct answer:** options 1, 3

---

## Question 06/60

**Type:** true/false
**Instruction:** Select the correct response:

At GlobalPharma, the IT lead suggests using Azure Private DNS zones to replace their custom DNS servers.

Statement: Private DNS zones in Azure can provide name resolution across VNets and eliminate the need for custom DNS solutions.

1. True
2. False

**Correct answer:** option 1

---

## Question 07/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

You are working at CloudRetail Corp. to configure Azure DNS for hosting domains. Which of the following are correct about Azure DNS? (Choose 2)

1. You can add a custom domain but do not need to verify it.
2. You can only add A records; other record types are not supported.
3. DNS zones host DNS records for a domain.
4. When a new tenant is created, it comes with a default domain in the form domainname.onmicrosoft.com.

**Correct answer:** options 3, 4

---

## Question 08/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

You are designing Autoscale rules for VM Scale Sets at FinBank Ltd. The system must dynamically adapt to demand spikes during peak trading hours.

Which configurations are essential for Autoscale?

1. Scale-in and scale-out parameters
2. Protocol awareness and traffic inspection
3. Manual approval before scaling each instance
4. Managed disks support
5. Minimum, maximum, and default number of VM instances

**Correct answer (portal key):** options 1, 4, 5

**Portal results screen, verbatim:**
- **Response:** Minimum, maximum, and default number of VM instances
- **Feedback:** Correct. Autoscale requires defined thresholds for instance count.
- **Response:** Scale-in and scale-out parameters
- **Feedback:** Correct. Scale-in/out parameters define how scaling reacts to metrics.
- **Correct answer:** Minimum, maximum, and default number of VM instances , Scale-in and scale-out parameters , Managed disks support
- **Score:** 0.67 out of 1

---

## Question 09/60

**Type:** matching
**Instruction:** Match each item to a choice:

You have joined EduTech University as a Cloud Admin. You are explaining to junior admins the different group types and membership options in Microsoft Entra ID.

Match the Group Type/Membership to its description:

**Items:**
1. Dynamic User Membership
2. Security Group
3. Microsoft 365 Group
4. Assigned Membership
5. Dynamic Device Membership

**Choices:**
1. Used to assign access to resources like SharePoint, Teams.
2. Admin manually adds/removes users.
3. Automatically adds members based on device attributes.
4. Automatically adds members based on user attributes.
5. Grants permissions for apps/resources in Azure.

**Correct answer:**
- Dynamic User Membership: Automatically adds members based on user attributes.
- Security Group: Grants permissions for apps/resources in Azure.
- Microsoft 365 Group: Used to assign access to resources like SharePoint, Teams.
- Assigned Membership: Admin manually adds/removes users.
- Dynamic Device Membership: Automatically adds members based on device attributes.

---

## Question 10/60

**Type:** matching
**Instruction:** Match each item to a choice:

You are advising BrightTech Ltd. on connecting to Azure VMs. Match each connection method with its description.

**Items:**
1. WinRM
2. Bastion
3. RDP
4. SSH

**Choices:**
1. Secure, encrypted logins for Linux-based VMs
2. GUI session for Windows VMs via TCP 3389
3. Browser-based secure RDP/SSH over SSL
4. Command-line session for Windows-based VMs

**Correct answer:**
- WinRM: Command-line session for Windows-based VMs
- Bastion: Browser-based secure RDP/SSH over SSL
- RDP: GUI session for Windows VMs via TCP 3389
- SSH: Secure, encrypted logins for Linux-based VMs

---

## Question 11/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At ShopSphere Ltd., you’re configuring an internal accounting application where traffic must stay inside the company’s private network and never be exposed to the internet.

Which scenarios are supported by an Internal Load Balancer in Azure?

1. Multi-tier applications inside a VNet
2. Line-of-business apps within the VNet
3. Cross-premises traffic via VPN
4. Internet-facing web applications

**Correct answer:** options 1, 2, 3

---

## Question 12/60

**Type:** true/false
**Instruction:** Select the correct response:

At TechNova, a manager claims that Reader role assignments can modify resources in a subscription.

“Azure RBAC Reader role grants modification rights on resources.”

1. True
2. False

**Correct answer:** option 2

---

## Question 13/60

**Type:** true/false
**Instruction:** Select the correct response:

The IT team, at AgriTech Solutions, wants to use Azure Spot Instances to cut costs. They are guaranteed to run continuously once started.

1. True
2. False

**Correct answer:** option 2

---

## Question 14/60

**Type:** matching
**Instruction:** Match each item to a choice:

You are working with EduTech University to review Azure routing. Match each route type to its description.

**Items:**
1. System Routes
2. Private Link
3. User-Defined Routes (UDRs)
4. Service Chaining

**Choices:**
1. Default Azure-created rules that handle traffic within VNets, across subnets, and to the internet.
2. Custom rules that let you control traffic flow by specifying next-hop targets.
3. Directs traffic from a VNet through a virtual appliance or gateway using user-defined routes.
4. Provides private connectivity to Azure services without exposing traffic to the internet.

**Correct answer:**
- System Routes: Default Azure-created rules that handle traffic within VNets, across subnets, and to the internet.
- Private Link: Provides private connectivity to Azure services without exposing traffic to the internet.
- User-Defined Routes (UDRs): Custom rules that let you control traffic flow by specifying next-hop targets.
- Service Chaining: Directs traffic from a VNet through a virtual appliance or gateway using user-defined routes.

---

## Question 15/60

**Type:** matching
**Instruction:** Match each item to a choice:

You are onboarding at FinSecure Ltd. and need to explain the Azure resource hierarchy to a new admin. Match the hierarchy levels with their purpose.

**Items:**
1. Resource Group
2. Resource
3. Management Group
4. Subscription

**Choices:**
1. Provides scope above subscriptions for policy and budget inheritance
2. Container for related resources of many types and regions
3. Logical unit of Azure services linked to billing and identity
4. Individual service instance such as a VM or storage account

**Correct answer:**
- Resource Group: Container for related resources of many types and regions
- Resource: Individual service instance such as a VM or storage account
- Management Group: Provides scope above subscriptions for policy and budget inheritance
- Subscription: Logical unit of Azure services linked to billing and identity

---

## Question 16/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

The IT security team, at BrightBank Ltd., wants to apply best practices when generating SAS tokens. Which are recommended? (Choose 2)

1. Share storage account keys with SAS for redundancy
2. Reference stored access policies where possible
3. Always use HTTPS when generating or distributing SAS
4. Use long-term expiration dates for convenience

**Correct answer:** options 2, 3

---

## Question 17/60

**Type:** single-select
**Instruction:** Select the correct response:

You are a cloud engineer at FinBank Ltd., deploying a customer-facing web app. The team wants automatic scaling based on CPU usage to ensure high availability during peak hours.

Which App Service Plan configuration should you enable?

1. Scale Out with autoscale rules
2. Use a free App Service Plan
3. Scale Up with more CPU and memory
4. Add deployment slots

**Correct answer:** option 1

---

## Question 18/60

**Type:** single-select
**Instruction:** Select the correct response:

Your manager, at GreenEnergy Corp, is debating whether to scale up a single powerful VM or scale out with multiple smaller VMs. They want flexibility and automation.

Which scaling method is most suitable?

1. Vertical Scaling
2. Horizontal Scaling
3. Manual Resizing
4. Availability Sets

**Correct answer:** option 2

---

## Question 19/60

**Type:** matching
**Instruction:** Match each item to a choice:

You join EcoEnergy Corp. where your team is configuring IP addresses for workloads. Match the IP type to its purpose.

**Items:**
1. Dynamic IP Address
2. Public IP Address
3. Private IP Address
4. Static IP Address

**Choices:**
1. Automatically assigned by Azure from available addresses
2. Used for internet-facing communication, like Azure public services
3. Used within a VNet or hybrid network connections
4. Manually selected and remains fixed within subnet’s range

**Correct answer:**
- Dynamic IP Address: Automatically assigned by Azure from available addresses
- Public IP Address: Used for internet-facing communication, like Azure public services
- Private IP Address: Used within a VNet or hybrid network connections
- Static IP Address: Manually selected and remains fixed within subnet’s range

---

## Question 20/60

**Type:** true/false
**Instruction:** Select the correct response:

At BrightBank, a new admin configures an NSG at the subnet level and assumes that rules will override NIC-level rules.

“NSG rules applied at the subnet level override rules applied at the NIC level.”

1. True
2. False

**Correct answer:** option 2

---

## Question 21/60

**Type:** single-select
**Instruction:** Select the correct response:

You are a cloud engineer at MediLink Health, tasked with setting up a patient portal. The portal needs to be accessed securely from the internet, and traffic must be distributed evenly across multiple Azure VMs.

Which Azure load balancing option should you implement?

1. Network Security Group
2. Azure Bastion
3. Public Load Balancer
4. Internal Load Balancer

**Correct answer:** option 3

---

## Question 22/60

**Type:** single-select
**Instruction:** Select the correct response:

You are a storage administrator at CloudRetail Ltd., where the analytics team needs a massively scalable store for unstructured text and binary data, including images and video files.

Which Azure storage service should you use?

1. Azure Blob Storage
2. Azure Tables
3. Azure Queues
4. Azure Files

**Correct answer:** option 1

---

## Question 23/60

**Type:** true/false
**Instruction:** Select the correct response:

As part of monitoring at FinSecure Ltd., the operations team wants to check if packets are allowed or denied when reaching a VM in Azure. They plan to use Network Watcher – IP Flow Verify.

Statement: Network Watcher’s IP Flow Verify can determine whether traffic is allowed or denied to or from a VM.

1. True
2. False

**Correct answer:** option 1

---

## Question 24/60

**Type:** single-select
**Instruction:** Select the correct response:

At EduTech University, the IT team wants to group virtual machines logically (e.g., web servers and app servers) to simplify rule management.

Which feature should they use?

1. Azure Firewall
2. Application Security Group
3. Network Security Group
4. Virtual Network

**Correct answer:** option 2

---

## Question 25/60

**Type:** single-select
**Instruction:** Select the correct response:

You are a network administrator at FinSecure Ltd. tasked with deploying a secure application in Azure. The team wants to logically represent their own network and extend it securely to Azure.

What should you implement?

1. Public IP Address
2. Subnet
3. Virtual Network
4. Application Security Group

**Correct answer:** option 3

---

## Question 26/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At GlobalPharma, the IT team is designing subnets within a VNet. They want to ensure security and easier management.

Which of the following are characteristics of subnets in Azure? (Choose 2)

1. Improve security and performance management
2. Can have overlapping address ranges with other subnets in the same VNet
3. Can be renamed or nested inside each other
4. Provide logical divisions within a virtual network

**Correct answer:** options 1, 4

---

## Question 27/60

**Type:** single-select
**Instruction:** Select the correct response:

Your company, TechNova, recently purchased Microsoft 365 services. The IT admin must assign licenses so employees can access tools like Teams, Exchange Online, and OneDrive.

What must be configured before assigning a Microsoft 365 license to a user?

1. Federation settings
2. Usage location
3. Group membership type
4. Administrative unit scope

**Correct answer:** option 2

---

## Question 28/60

**Type:** single-select
**Instruction:** Select the correct response:

The dev team, at Contoso Global Pharma, wants to deploy containerized microservices quickly without managing virtual machines or Kubernetes clusters.

Which Azure service best fits this need?

1. Azure Kubernetes Service (AKS)
2. Azure Virtual Machines
3. Azure Functions
4. Azure Container Instances (ACI)

**Correct answer:** option 4

---

## Question 29/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

You are deploying an app, at MediLink Health, that requires custom domains, SSL certificates, and daily backups.

Which App Service Plan tiers support these requirements? (Choose 2)

1. Shared
2. Free
3. Premium
4. Isolated
5. Standard

**Correct answer:** options 3, 5

---

## Question 30/60

**Type:** single-select
**Instruction:** Select the correct response:

You are a cloud engineer at MediHealth Systems. The DevOps team wants to automate VM operations using the Azure CLI. They ask you which command will restart a virtual machine named MyVm in a resource group called MyResourceGroup.

What is the correct command?

1. az group restart -n MyResourceGroup -n MyVm
2. az resource restart -g MyResourceGroup -n MyVm
3. az vm start -g MyResourceGroup -n MyVm
4. az vm restart -g MyResourceGroup -n MyVm

**Correct answer:** option 4

---

## Question 31/60

**Type:** true/false
**Instruction:** Select the correct response:

At BrightBank, the DevOps team is defining ARM templates. A developer suggests parameters are hard-coded values and cannot be changed at runtime.

Statement: Parameters in ARM templates are always fixed values and cannot be customized during deployment.

Is the above statement true or false?

1. True
2. False

**Correct answer:** option 2

---

## Question 32/60

**Type:** true/false
**Instruction:** Select the correct response:

At GlobalPharma, a security architect claims: “With VNet Peering, the IP address ranges of the two VNets can overlap, as Azure will automatically translate them.”

1. True
2. False

**Correct answer:** option 2

---

## Question 33/60

**Type:** matching
**Instruction:** Match each item to a choice:

You join EduTech University as a cloud solutions architect. A junior asks you to explain key sections of a JSON ARM template. Match each JSON section with its purpose:

**Items:**
1. Outputs
2. Parameters
3. Resources
4. Variables

**Choices:**
1. Stores values you want to reuse throughout the template
2. Allows configurable input values during deployment
3. Returns values after deployment for use elsewhere
4. Defines Azure services and components to deploy

**Correct answer:**
- Outputs: Returns values after deployment for use elsewhere
- Parameters: Allows configurable input values during deployment
- Resources: Defines Azure services and components to deploy
- Variables: Stores values you want to reuse throughout the template

---

## Question 34/60

**Type:** single-select
**Instruction:** Select the correct response:

You are an IT administrator at CloudRetail Corp. tasked with creating a new subscription for the marketing team. The finance manager asks who can actually create Azure subscriptions.

What is the fundamental requirement to create a subscription?

1. Any user assigned the Reader role in Azure
2. Any external user invited as a guest in Entra ID
3. Any user with a Microsoft account
4. Only identities in Microsoft Entra ID or a trusted directory

**Correct answer:** option 4

---

## Question 35/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

Your company, CloudRetail Corp., is adopting Bicep for deployments. They want to know what additional capabilities Bicep provides.

Which of the following are true about Bicep files? (Choose 2)

1. Provide smaller modules that can be referenced in main templates
2. Automatically detect resource dependencies
3. Replace Azure Monitor alerts
4. Eliminate the need for JSON ARM templates

**Correct answer:** options 1, 2

---

## Question 36/60

**Type:** single-select
**Instruction:** Select the correct response:

You are an IT administrator at FinSecure Ltd., tasked with creating new user accounts. The HR department wants to ensure that each employee’s account is used for both authentication and authorization in Azure services.

What is the fundamental requirement before an employee can access Azure services?

1. A Security Group membership
2. An Administrative Unit assignment
3. A Microsoft Entra ID User Account
4. A Microsoft 365 license

**Correct answer:** option 3

---

## Question 37/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At HealthSync Hospital, the IT security team wants to deploy self-service password reset (SSPR) for doctors and nurses. They must determine what options are configurable for authentication.

Which of the following can be chosen as authentication methods for SSPR? (Choose 2)

1. Hardware token
2. Phone call
3. Username and password re-entry
4. Email

**Correct answer:** options 2, 4

---

## Question 38/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At FinSecure Ltd., you are designing a hub-and-spoke network model. To avoid deploying multiple VPN gateways, you want spokes to reuse the hub’s gateway.

Which configurations enable this setup? (Choose 2)

1. Add a Private Link in each spoke VNet
2. Configure overlapping IP ranges
3. Enable Use Remote Gateway on the spoke VNet
4. Enable Gateway Transit on the hub VNet

**Correct answer:** options 3, 4

---

## Question 39/60

**Type:** true/false
**Instruction:** Select the correct response:

The IT team, at EduSmart University, configures SAS tokens for student access. A junior admin claims: A Shared Access Signature (SAS) provides permanent access to storage resources until revoked.

Is the above claim true or false?

1. True
2. False

**Correct answer:** option 2

---

## Question 40/60

**Type:** single-select
**Instruction:** Select the correct response:

You are a cloud engineer at RetailOne Corp, tasked with deploying VMs for an e-commerce platform. To comply with local regulations and minimize latency, management insists that VMs be deployed in a region close to customers in Germany.

Which factor should primarily guide your VM deployment decision?

1. Choose a region with the highest VM SKU availability
2. Choose a region where support staff are located
3. Choose the cheapest available Azure region
4. Choose a region geographically close to users

**Correct answer:** option 4

---

## Question 41/60

**Type:** true/false
**Instruction:** Select the correct response:

A helpdesk admin, at CloudRetail Corp., accidentally deletes a user account. The manager panics, thinking the account is lost forever.

Statement: “In Microsoft Entra ID, a deleted user account can be restored within 30 days.”

1. True
2. False

**Correct answer:** option 1

---

## Question 42/60

**Type:** true/false
**Instruction:** Select the correct response:

At EcoEnergy Solutions, an admin applied a resource lock at the subscription level to protect critical workloads. A developer insists resources inside the subscription can still be deleted by owners.

“Resource locks at the subscription level prevent deletion of any resource within that subscription.”

1. True
2. False

**Correct answer:** option 1

---

## Question 43/60

**Type:** matching
**Instruction:** Match each item to a choice:

You are planning maintenance strategies for VMs at TechWave Ltd. Match the event type with the appropriate Azure platform action.

**Items:**
1. Unexpected Downtime
2. Unplanned Hardware Maintenance
3. Planned Maintenance

**Choices:**
1. Automatically migrate (heal) the VM
2. No action required from the user
3. Live migration initiated

**Correct answer:**
- Unexpected Downtime: Automatically migrate (heal) the VM
- Unplanned Hardware Maintenance: Live migration initiated
- Planned Maintenance: No action required from the user

---

## Question 44/60

**Type:** matching
**Instruction:** Match each item to a choice:

At EduSmart University, the IT team is mapping Application Gateway components to their respective roles to handle requests for multiple departments’ portals.

Match each Application Gateway component with its function:

**Items:**
1. Backend Pool
2. Routing Rules
3. Web Application Firewall (WAF)
4. Listener
5. Health Probe

**Choices:**
1. Validates the availability of backend servers.
2. Accepts requests on specific ports and protocols.
3. Applies security filtering to incoming HTTP/S traffic.
4. Defines how requests are routed (basic or path-based).
5. Associates incoming traffic to backend targets.

**Correct answer:**
- Backend Pool: Associates incoming traffic to backend targets.
- Routing Rules: Defines how requests are routed (basic or path-based).
- Web Application Firewall (WAF): Applies security filtering to incoming HTTP/S traffic.
- Listener: Accepts requests on specific ports and protocols.
- Health Probe: Validates the availability of backend servers.

---

## Question 45/60

**Type:** true/false
**Instruction:** Select the correct response:

The operations team, at PayCloud Systems, claims: Storage Service Encryption (SSE) is optional and must be manually enabled for each storage account.

Is the claim true or false?

1. True
2. False

**Correct answer:** option 2

---

## Question 46/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

Your architecture team, at BrightBank Ltd., wants to evaluate Azure Container Apps. Which benefits are true for this service? (Choose 2)

1. Enables microservices orchestration without cluster management
2. Provides full control over Kubernetes master nodes
3. Handles OS upgrades, scaling, and failover automatically
4. Only supports Linux containers
5. Requires manual networking setup for all containers

**Correct answer:** options 1, 3

---

## Question 47/60

**Type:** single-select
**Instruction:** Select the correct response:

Researchers at Contoso Global Pharma, need to store frequently accessed clinical trial files, while archival data should go into a cheaper long-term tier.

Which storage tier is best for archival data?

1. Archive Tier
2. Cold Tier
3. Cool Tier
4. Hot Tier

**Correct answer:** option 1

---

## Question 48/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

You are part of the cloud infrastructure team at FinSecure Ltd.. To reduce errors, the team is considering using ARM templates instead of manual configuration.

Which of the following are key advantages of ARM templates? (Choose 2)

1. Reduce manual, error-prone, repetitive tasks
2. Replace Azure AD for identity management
3. Express complex deployments as code
4. Provide packet inspection for security compliance

**Correct answer:** options 1, 3
**Typo (sic):** "Ltd.."

---

## Question 49/60

**Type:** single-select
**Instruction:** Select the correct response:

You are a cloud administrator at TechLogix Corp.. Your team is expanding operations into a new Azure region. They need to connect an existing VNet in East US with a new VNet in West Europe using Azure’s backbone, without exposing traffic to the internet.

Which feature should you configure?

1. Site-to-Site VPN
2. ExpressRoute
3. VNet Peering (Global)
4. Private Endpoint

**Correct answer:** option 3
**Typo (sic):** "Corp.."

---

## Question 50/60

**Type:** matching
**Instruction:** Match each item to a choice:

You are helping FinSecure Ltd. choose between scaling methods for App Services. Match the scaling type to its description.

**Items:**
1. Autoscale
2. Scale Up
3. Scale Out
4. Manual Scaling

**Choices:**
1. Horizontal scaling across instances
2. Add more CPU, memory, or storage to the plan
3. Requires admin to change number of instances manually
4. Increase/decrease number of VM instances automatically

**Correct answer:**
- Autoscale: Increase/decrease number of VM instances automatically
- Scale Up: Add more CPU, memory, or storage to the plan
- Scale Out: Horizontal scaling across instances
- Manual Scaling: Requires admin to change number of instances manually

---

## Question 51/60

**Type:** matching
**Instruction:** Match each item to a choice:

You are briefing junior admins at BrightBank about Azure RBAC concepts. Help them match each concept to its definition to make them to reinforce their understanding.

**Items:**
1. Scope
2. Role Definition
3. Role Assignment
4. Security Principal

**Choices:**
1. Attaching a role definition to a principal at a scope
2. User, group, or service principal requesting access
3. Defines the boundary of access such as subscription or resource group
4. Collection of permissions (allowed actions)

**Correct answer:**
- Scope: Defines the boundary of access such as subscription or resource group
- Role Definition: Collection of permissions (allowed actions)
- Role Assignment: Attaching a role definition to a principal at a scope
- Security Principal: User, group, or service principal requesting access

**Typo (sic):** "to make them to reinforce"

---

## Question 52/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

You are tasked with configuring Azure VMs for a hospital management solution. The CIO at HealthLink Systems, wants both resilience and high uptime.

Which configurations should you implement to meet a 99.95% SLA?

1. Deploy a single large VM instance
2. Configure a Load Balancer with the Availability Set
3. Use Availability Zones in the same region
4. Use unmanaged disks
5. Place two or more VMs in an Availability Set

**Correct answer:** options 2, 5

---

## Question 53/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At GlobalPharma, IT is comparing Microsoft Entra ID P1 vs P2 licenses to decide which plan to adopt for their global workforce.

Which of the following are features available only in P2? (Choose 2)

1. Self-service password reset
2. Identity Protection (risk-based conditional access)
3. Privileged Identity Management (PIM)
4. Multi-factor authentication

**Correct answer:** options 2, 3

---

## Question 54/60

**Type:** single-select
**Instruction:** Select the correct response:

A fintech company, PayCloud Systems, wants to redirect client traffic based on different URL paths (e.g., /loans to one backend pool and /cards to another) using Application Gateway.

Which routing method should they configure?

1. Path-based routing
2. Multi-site routing
3. Global redirection
4. Round-robin routing

**Correct answer:** option 1

---

## Question 55/60

**Type:** single-select
**Instruction:** Select the correct response:

You are the lead cloud architect at GlobalPharma, tasked with cost optimization. The CFO asks how billing information can be logically rolled up for departments like R&D, Sales, and HR.

Which feature provides this capability?

1. Azure Blueprints
2. Resource Groups
3. Resource Tagging
4. Azure Policy

**Correct answer:** option 3

---

## Question 56/60

**Type:** multi-select
**Instruction:** Select the correct response(s):

At MediTech Global, the operations team is planning Azure region deployment. They want to ensure resilience and compliance with local regulations.

Which considerations are correct when selecting a region? (Choose 2)

1. Default subscription quota per region
2. Pairing of regions for high availability
3. Data residency requirements
4. Tagging strategy for resources

**Correct answer:** options 2, 3

---

## Question 57/60

**Type:** matching
**Instruction:** Match each item to a choice:

You are asked to review Azure Storage options. Match the storage type to its use case.

**Items:**
1. Azure Blob Storage
2. Azure Table Storage
3. Azure Queue Storage
4. Azure File Storage

**Choices:**
1. Managed SMB file shares for lift-and-shift applications
2. Massively scalable object storage for unstructured data
3. Reliable messaging between application components
4. NoSQL store for structured, non-relational datasets

**Correct answer:**
- Azure Blob Storage: Massively scalable object storage for unstructured data
- Azure Table Storage: NoSQL store for structured, non-relational datasets
- Azure Queue Storage: Reliable messaging between application components
- Azure File Storage: Managed SMB file shares for lift-and-shift applications

---

## Question 58/60

**Type:** matching
**Instruction:** Match each item to a choice:

Your team, at ShopSphere Ltd., is reviewing App Service deployment slot features. Match each slot-related capability with its purpose.

**Items:**
1. Custom Domain Mapping
2. Staging Slot
3. Auto Swap
4. Slot-Specific Settings

**Choices:**
1. Ensures a smooth, zero-downtime switch to production
2. Keeps configurations unique between slots (e.g., connection strings)
3. Used for validating changes before pushing to production
4. Redirects default app URL to a branded domain

**Correct answer:**
- Custom Domain Mapping: Redirects default app URL to a branded domain
- Staging Slot: Used for validating changes before pushing to production
- Auto Swap: Ensures a smooth, zero-downtime switch to production
- Slot-Specific Settings: Keeps configurations unique between slots (e.g., connection strings)

---

## Question 59/60

**Type:** true/false
**Instruction:** Select the correct response:

You are working at EduSmart University, and a colleague states: App Service backups can be configured for Free and Shared plans.

1. True
2. False

**Correct answer:** option 2

---

## Question 60/60

**Type:** matching
**Instruction:** Match each item to a choice:

At MediTech Global, the team is setting up DNS delegation. Match the DNS concept with its description.

**Items:**
1. Custom Domain Verification
2. Alias Record
3. NS Records
4. DNS Zone

**Choices:**
1. Hosts the DNS records for a specific domain
2. Used when delegating a domain to Azure DNS by updating registrar
3. Proves ownership of a domain added to Azure DNS
4. Points subdomains or resources dynamically within Azure

**Correct answer:**
- Custom Domain Verification: Proves ownership of a domain added to Azure DNS
- Alias Record: Points subdomains or resources dynamically within Azure
- NS Records: Used when delegating a domain to Azure DNS by updating registrar
- DNS Zone: Hosts the DNS records for a specific domain
