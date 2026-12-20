# MS Level Up AZ-305 Question Bank 3

Set: MS Level Up AZ-305, practice set 3 (chat AZ305-3). 60 questions, 1 point each.

## Header

**Source of answers:** The portal showed no answer key for this set, so the correct answers are working answers reasoned from Microsoft documentation, with one exception. Question 42/60 uses the portal key, taken from the results screen. The working answer to 42/60 was options 1, 2 and 3 and scored 0.5 out of 1, so treat the other answers as unverified until checked against a portal key.

**Numbering:** Options are numbered 1, 2, 3, 4 in on-screen order, top to bottom. The portal shows no labels. For matching questions, items and choices are numbered separately. Choices are numbered in on-screen order, left to right, top to bottom. Typographic quotes and apostrophes are written as straight ASCII characters. No portal typos were seen.

**Case studies:** None. Question 34/60 names Contoso, but its scenario is standalone, so there is no shared case-study section.

**Repeat pairs within this set (same text, options or items reordered):**

- 3/60 and 52/60
- 4/60 and 26/60
- 9/60 and 19/60
- 12/60 and 24/60
- 13/60 and 47/60
- 14/60 and 56/60
- 16/60 and 21/60
- 23/60 and 48/60
- 28/60 and 30/60
- 29/60 and 44/60
- 32/60 and 57/60
- 33/60 and 49/60
- 41/60 and 58/60

**Repeats from other sets:** 4/60 (AZ305-1 2/60), 23/60 (AZ305-2 60/60), 27/60 (AZ305-1 1/60), 28/60 (AZ305-1 3/60), 53/60 (AZ305-2 59/60).

**Related but not repeats:** 2/60 and 60/60 (StandardV2 NAT gateway), 7/60 and 35/60 (Azure Bastion), 12/60 and 45/60 (ExpressRoute).

**Flagged for verification against an official source:**

- 2/60 and 60/60: StandardV2 NAT gateway capabilities (zone redundancy, IPv6, flow logs)
- 14/60 and 56/60: serverless compute tier in the Hyperscale service tier
- 18/60: container-level versus version-level immutability
- 25/60: number of correct controls not stated on screen
- 42/60: resolved by the portal key (NFS soft delete is not correct)

---

## Question 1/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which advantages does Azure Virtual WAN add over a self-managed hub-spoke topology?

**Options:**

1. Removal of any need for on-premises VPN devices or ExpressRoute circuits
2. Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
3. Full-meshed hubs among Azure virtual networks
4. Branch-to-Azure and branch-to-branch connectivity

**Correct answer:** Select options 2, 3 and 4.

- Option 2: Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
- Option 3: Full-meshed hubs among Azure virtual networks
- Option 4: Branch-to-Azure and branch-to-branch connectivity

## Question 2/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which capabilities does the StandardV2 NAT gateway SKU add over the Standard SKU?

**Options:**

1. Support for unsolicited inbound connections from the internet
2. Removal of the requirement for any public IP address
3. Flow log support for outbound traffic analysis
4. Zone redundancy across all availability zones in a region

**Correct answer:** Select options 3 and 4.

- Option 3: Flow log support for outbound traffic analysis
- Option 4: Zone redundancy across all availability zones in a region

**Note:** Flag for the question bank: StandardV2 NAT gateway capabilities. Related to 60/60.

## Question 3/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** How is an Azure landing zone described in the course?

**Options:**

1. A billing container that groups subscriptions for chargeback reporting
2. A vault that stores recovery points for Azure and hybrid workloads
3. A migration tool that discovers and assesses on-premises servers before a move to Azure
4. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

**Correct answer:** Select option 4.

- Option 4: An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

**Note:** Repeated at 52/60.

## Question 4/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the cloud migration strategy to the business driver that leads to it.

**Items:**

1. Replatform
2. Rehost
3. Rearchitect
4. Retire

**Choices:**

1. The workload is redundant or low value and should be decommissioned
2. Architecture changes are needed to unlock cloud-native capabilities
3. Minimal business disruption is required and no modernization is planned in the near future
4. PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability

**Correct matches:**

- Item 1, Replatform: Choice 4, PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Item 2, Rehost: Choice 3, Minimal business disruption is required and no modernization is planned in the near future
- Item 3, Rearchitect: Choice 2, Architecture changes are needed to unlock cloud-native capabilities
- Item 4, Retire: Choice 1, The workload is redundant or low value and should be decommissioned

**Note:** Repeat of 2/60 in set AZ305-1. Repeated at 26/60.

## Question 5/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A customer must move 200 TB of archive data into Azure as a one-time bulk transfer from a site with very limited WAN bandwidth. Which data migration path should you recommend?

**Options:**

1. Site-to-site VPN
2. Azure Data Box
3. Public internet transfer
4. ExpressRoute

**Correct answer:** Select option 2.

- Option 2: Azure Data Box

## Question 6/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Azure Cosmos DB for Table and Azure Table Storage share the same table data model and expose the same create, delete, update, and query operations through their SDKs.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

## Question 7/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which statements about Azure Bastion are accurate?

**Options:**

1. It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS
2. It removes the need to expose RDP and SSH public IP addresses on your virtual machines
3. It removes the need for network security groups anywhere in the virtual network
4. It inspects HTTP traffic and blocks OWASP Top 10 attacks

**Correct answer:** Select options 1 and 2.

- Option 1: It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS
- Option 2: It removes the need to expose RDP and SSH public IP addresses on your virtual machines

## Question 8/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which practices are recommended when designing an Azure Key Vault solution?

**Options:**

1. Turn on soft delete and purge protection
2. Restrict access with the vault firewall and virtual network service endpoints, granting least privilege
3. Separate key vaults by application, because a vault defines a security boundary
4. Grant every developer the Owner role on the production vault so that deployments never block

**Correct answer:** Select options 1, 2 and 3.

- Option 1: Turn on soft delete and purge protection
- Option 2: Restrict access with the vault firewall and virtual network service endpoints, granting least privilege
- Option 3: Separate key vaults by application, because a vault defines a security boundary

## Question 9/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Migrate tool to its usage.

**Items:**

1. Server Assessment
2. Web App Assessment
3. Data Box
4. Database Assessment

**Choices:**

1. Moves large amounts of offline data to Azure
2. Assesses on-premises web apps and migrates them to Azure
3. Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
4. Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs

**Correct matches:**

- Item 1, Server Assessment: Choice 3, Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Item 2, Web App Assessment: Choice 2, Assesses on-premises web apps and migrates them to Azure
- Item 3, Data Box: Choice 1, Moves large amounts of offline data to Azure
- Item 4, Database Assessment: Choice 4, Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs

**Note:** Repeated at 19/60.

## Question 10/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** The Basic tier of Azure Service Bus supports both queues and topics with subscriptions.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

## Question 11/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which situations are presented as good fits for Azure Container Instances (ACI)?

**Options:**

1. Rapidly provisioned development, test, or proof-of-concept environments
2. Short-lived processes such as scheduled batch or ETL jobs
3. A large microservices platform that needs automatic cluster node and pod scaling
4. Burst capacity that overflows from Azure Kubernetes Service

**Correct answer:** Select options 1, 2 and 4.

- Option 1: Rapidly provisioned development, test, or proof-of-concept environments
- Option 2: Short-lived processes such as scheduled batch or ETL jobs
- Option 4: Burst capacity that overflows from Azure Kubernetes Service

## Question 12/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

**Note:** Repeated at 24/60.

## Question 13/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure network security service to its purpose.

**Items:**

1. Web Application Firewall
2. Azure Private Link
3. Azure Firewall
4. Network security group

**Choices:**

1. A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
2. A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
3. Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
4. Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure

**Correct matches:**

- Item 1, Web Application Firewall: Choice 3, Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Item 2, Azure Private Link: Choice 4, Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- Item 3, Azure Firewall: Choice 2, A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Item 4, Network security group: Choice 1, A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both

**Note:** Repeated at 47/60.

## Question 14/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

**Note:** Flag for the question bank: Hyperscale serverless support. Repeated at 56/60.

## Question 15/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Traffic Manager routing method to the requirement it meets.

**Items:**

1. Weighted
2. Performance
3. Geographic
4. Priority

**Choices:**

1. Split traffic across endpoints using weight coefficients
2. Return the endpoint with the lowest measured network latency for the user's IP address range
3. Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs
4. Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable

**Correct matches:**

- Item 1, Weighted: Choice 1, Split traffic across endpoints using weight coefficients
- Item 2, Performance: Choice 2, Return the endpoint with the lowest measured network latency for the user's IP address range
- Item 3, Geographic: Choice 3, Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs
- Item 4, Priority: Choice 4, Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable

## Question 16/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

**Note:** Repeated at 21/60.

## Question 17/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** An offline database migration keeps live data continuously synchronized so that you can cut over to Azure at any time.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

## Question 18/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Immutable blob storage policies are configured at the container level and apply to all objects within that container.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

**Note:** Flag for the question bank: container-level versus version-level immutability.

## Question 19/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Migrate tool to its usage.

**Items:**

1. Web App Assessment
2. Server Assessment
3. Database Assessment
4. Data Box

**Choices:**

1. Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
2. Assesses on-premises web apps and migrates them to Azure
3. Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
4. Moves large amounts of offline data to Azure

**Correct matches:**

- Item 1, Web App Assessment: Choice 2, Assesses on-premises web apps and migrates them to Azure
- Item 2, Server Assessment: Choice 1, Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Item 3, Database Assessment: Choice 3, Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Item 4, Data Box: Choice 4, Moves large amounts of offline data to Azure

**Note:** Repeat of 9/60.

## Question 20/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which endpoint types can be added to an Azure Traffic Manager profile?

**Options:**

1. Azure endpoints for services hosted in Azure, such as web apps and public IP address resources
2. Private endpoints exposed through Azure Private Link
3. Nested endpoints that reference a child Traffic Manager profile
4. External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure

**Correct answer:** Select options 1, 3 and 4.

- Option 1: Azure endpoints for services hosted in Azure, such as web apps and public IP address resources
- Option 3: Nested endpoints that reference a child Traffic Manager profile
- Option 4: External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure

## Question 21/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

**Note:** Repeat of 16/60.

## Question 22/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the data classification to the Azure storage service used for it.

**Items:**

1. Azure Cosmos DB
2. Azure Files
3. Azure SQL Database
4. Azure Blob Storage

**Choices:**

1. Semi-structured data such as JSON documents whose fields differ from one record to the next
2. SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
3. Structured relational data with a fixed shared schema of tables, rows, columns, and keys
4. Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema

**Correct matches:**

- Item 1, Azure Cosmos DB: Choice 1, Semi-structured data such as JSON documents whose fields differ from one record to the next
- Item 2, Azure Files: Choice 2, SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
- Item 3, Azure SQL Database: Choice 3, Structured relational data with a fixed shared schema of tables, rows, columns, and keys
- Item 4, Azure Blob Storage: Choice 4, Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema

## Question 23/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the compute or integration service to the requirement it satisfies.

**Items:**

1. Azure Batch
2. Virtual machine scale sets
3. Azure Logic Apps
4. Azure Functions

**Choices:**

1. Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
2. Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
3. Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
4. Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services

**Correct matches:**

- Item 1, Azure Batch: Choice 1, Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Item 2, Virtual machine scale sets: Choice 3, Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Item 3, Azure Logic Apps: Choice 4, Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Item 4, Azure Functions: Choice 2, Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse

**Note:** Repeat of 60/60 in set AZ305-2. Repeated at 48/60.

## Question 24/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

**Note:** Repeat of 12/60.

## Question 25/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Under the Zero Trust guidance, which controls can be required once conditions such as user and role, device compliance, location, and client app have been evaluated?

**Options:**

1. Block legacy authentication
2. Permanently disable multifactor authentication for trusted office locations
3. Require multifactor authentication
4. Force a password reset

**Correct answer:** Select options 1, 3 and 4.

- Option 1: Block legacy authentication
- Option 3: Require multifactor authentication
- Option 4: Force a password reset

**Note:** Flag for the question bank: the number of correct controls is not stated on screen. Answer follows the Zero Trust Conditional Access policy set (block legacy authentication, require MFA, require password change).

## Question 26/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the cloud migration strategy to the business driver that leads to it.

**Items:**

1. Replatform
2. Rehost
3. Rearchitect
4. Retire

**Choices:**

1. The workload is redundant or low value and should be decommissioned
2. Minimal business disruption is required and no modernization is planned in the near future
3. Architecture changes are needed to unlock cloud-native capabilities
4. PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability

**Correct matches:**

- Item 1, Replatform: Choice 4, PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Item 2, Rehost: Choice 2, Minimal business disruption is required and no modernization is planned in the near future
- Item 3, Rearchitect: Choice 3, Architecture changes are needed to unlock cloud-native capabilities
- Item 4, Retire: Choice 1, The workload is redundant or low value and should be decommissioned

**Note:** Repeat of 4/60.

## Question 27/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Files storage tier to the workload it suits.

**Items:**

1. Transaction optimized
2. Cool
3. Hot
4. Premium

**Choices:**

1. Cost-efficient HDD-backed storage optimized for online archive scenarios
2. HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications
3. HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
4. SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting

**Correct matches:**

- Item 1, Transaction optimized: Choice 2, HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications
- Item 2, Cool: Choice 1, Cost-efficient HDD-backed storage optimized for online archive scenarios
- Item 3, Hot: Choice 3, HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
- Item 4, Premium: Choice 4, SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting

**Note:** Repeat of 1/60 in set AZ305-1.

## Question 28/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** What does a Log Analytics workspace provide?

**Options:**

1. A geographic location for the storage of collected log data
2. Automatic replication of collected log data to every Azure region
3. Data isolation, so that different users can be granted different access rights
4. A scope for configuring settings such as pricing tier, retention, and data capping

**Correct answer:** Select options 1, 3 and 4.

- Option 1: A geographic location for the storage of collected log data
- Option 3: Data isolation, so that different users can be granted different access rights
- Option 4: A scope for configuring settings such as pricing tier, retention, and data capping

**Note:** Repeat of 3/60 in set AZ305-1. Repeated at 30/60.

## Question 29/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

**Options:**

1. A single privileged user account granted the Storage Blob Data Contributor role
2. An application service principal with a client secret held in application configuration
3. A user-assigned managed identity shared by the virtual machines
4. A system-assigned managed identity on each virtual machine

**Correct answer:** Select option 3.

- Option 3: A user-assigned managed identity shared by the virtual machines

**Note:** Repeated at 44/60.

## Question 30/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** What does a Log Analytics workspace provide?

**Options:**

1. A geographic location for the storage of collected log data
2. A scope for configuring settings such as pricing tier, retention, and data capping
3. Automatic replication of collected log data to every Azure region
4. Data isolation, so that different users can be granted different access rights

**Correct answer:** Select options 1, 2 and 4.

- Option 1: A geographic location for the storage of collected log data
- Option 2: A scope for configuring settings such as pricing tier, retention, and data capping
- Option 4: Data isolation, so that different users can be granted different access rights

**Note:** Repeat of 28/60.

## Question 31/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A regional web application requires Layer 7 load balancing with TLS termination, URL path-based routing to different backend pools, and protection against SQL injection and cross-site scripting. Which service should you recommend?

**Options:**

1. Azure Load Balancer
2. Azure NAT Gateway
3. Azure Traffic Manager
4. Azure Application Gateway with Web Application Firewall

**Correct answer:** Select option 4.

- Option 4: Azure Application Gateway with Web Application Firewall

## Question 32/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**

1. Locally redundant storage (LRS)
2. Geo-zone-redundant storage (GZRS)
3. Geo-redundant storage (GRS)
4. Zone-redundant storage (ZRS)

**Choices:**

1. A node within a single datacenter becoming unavailable
2. A region-wide outage in the primary region, by replicating to a secondary region
3. An entire datacenter or availability zone in the primary region becoming unavailable
4. A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

**Correct matches:**

- Item 1, Locally redundant storage (LRS): Choice 1, A node within a single datacenter becoming unavailable
- Item 2, Geo-zone-redundant storage (GZRS): Choice 4, A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- Item 3, Geo-redundant storage (GRS): Choice 2, A region-wide outage in the primary region, by replicating to a secondary region
- Item 4, Zone-redundant storage (ZRS): Choice 3, An entire datacenter or availability zone in the primary region becoming unavailable

**Note:** Repeated at 57/60.

## Question 33/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** In the vCore-based purchasing model, which Azure SQL Database service tier is designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

**Options:**

1. Standard
2. Business Critical
3. General Purpose
4. Basic

**Correct answer:** Select option 2.

- Option 2: Business Critical

**Note:** Repeated at 49/60.

## Question 34/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** Contoso wants to lift and shift an on-premises SQL Server estate to Azure without redesigning its applications. The workload depends on SQL Server Agent, common language runtime (CLR), Database Mail, and distributed transactions, and the team does not want to patch an operating system. Which deployment option should you recommend?

**Options:**

1. SQL Server on Azure Virtual Machines
2. Azure SQL Database, single database
3. Azure Cosmos DB for NoSQL
4. Azure SQL Managed Instance

**Correct answer:** Select option 4.

- Option 4: Azure SQL Managed Instance

## Question 35/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** When should you recommend Azure Bastion?

**Options:**

1. When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS
2. When administrators need to reach virtual machines across multiple peered virtual networks
3. When public web applications need protection from OWASP Top 10 vulnerabilities
4. When you want to stop exposing public IP addresses for RDP and SSH on your VMs

**Correct answer:** Select options 1, 2 and 4.

- Option 1: When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS
- Option 2: When administrators need to reach virtual machines across multiple peered virtual networks
- Option 4: When you want to stop exposing public IP addresses for RDP and SSH on your VMs

## Question 36/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** System routes that Azure creates in a subnet route table can be edited directly after they are created.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

## Question 37/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A large enterprise application has its database, web front end, and networking managed by three different teams, each with its own security, compliance, and deployment lifecycle. Which resource group design should you recommend?

**Options:**

1. One resource group per Azure region, regardless of which team owns the component
2. Separate resource groups per component, so access control, governance, and deployment stay independent
3. No resource groups at all, applying role assignments directly to each resource
4. A single resource group holding every resource, for simpler monitoring and clean-up

**Correct answer:** Select option 2.

- Option 2: Separate resource groups per component, so access control, governance, and deployment stay independent

## Question 38/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** An application must hold more than 80 GB of queued messages, must track processing progress for an individual message so that a second worker can resume if the first one crashes, and requires server-side logs of all transactions executed against the queue. Which service should you recommend?

**Options:**

1. Azure Service Bus queue on the Premium tier
2. Azure Queue Storage
3. Azure Event Grid custom topic
4. Azure Event Hubs

**Correct answer:** Select option 2.

- Option 2: Azure Queue Storage

## Question 39/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** An Azure NAT gateway permits unsolicited inbound connections from the internet, provided a network security group rule allows them.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

## Question 40/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the messaging or eventing service to the scenario it best fits.

**Items:**

1. Azure Event Hubs
2. Azure Service Bus queue
3. Azure Event Grid
4. Azure Service Bus topic

**Choices:**

1. Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
2. Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message
3. A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
4. Millions of camera and sensor events per second are streamed for real-time analysis and later storage

**Correct matches:**

- Item 1, Azure Event Hubs: Choice 4, Millions of camera and sensor events per second are streamed for real-time analysis and later storage
- Item 2, Azure Service Bus queue: Choice 1, Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
- Item 3, Azure Event Grid: Choice 3, A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
- Item 4, Azure Service Bus topic: Choice 2, Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message

## Question 41/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Microsoft Entra capability to the requirement it addresses.

**Items:**

1. Microsoft Entra External ID (external tenant)
2. Microsoft Entra B2B
3. Microsoft Entra ID
4. Conditional Access

**Choices:**

1. Collaborate securely with guest users and external business partners such as suppliers and vendors
2. Control how customers sign up, sign in, and manage their profiles in your applications
3. Provide identity and access management for employees in a cloud or hybrid environment
4. Bring signals together into if-then policy decisions that allow access, block access, or require MFA

**Correct matches:**

- Item 1, Microsoft Entra External ID (external tenant): Choice 2, Control how customers sign up, sign in, and manage their profiles in your applications
- Item 2, Microsoft Entra B2B: Choice 1, Collaborate securely with guest users and external business partners such as suppliers and vendors
- Item 3, Microsoft Entra ID: Choice 3, Provide identity and access management for employees in a cloud or hybrid environment
- Item 4, Conditional Access: Choice 4, Bring signals together into if-then policy decisions that allow access, block access, or require MFA

**Note:** Repeated at 58/60.

## Question 42/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which statements about soft delete for Azure Files are accurate?

**Options:**

1. The retention period is configurable between 1 and 365 days
2. It applies to NFS file shares as well as SMB file shares
3. It is enabled at the storage account level
4. The retention period is fixed at 30 days

**Correct answer:** Select options 1 and 3.

- Option 1: The retention period is configurable between 1 and 365 days
- Option 3: It is enabled at the storage account level

**Note:** Answer source: portal key (results screen). The working answer was options 1, 2 and 3 and scored 0.5 out of 1. NFS soft delete is not part of the portal answer.

## Question 43/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match each Azure governance construct to its purpose.

**Items:**

1. Resource group
2. Subscription
3. Management group
4. Resource tag

**Choices:**

1. A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
2. A container used to manage access, policy, and compliance across multiple subscriptions
3. Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce
4. A logical container that is a unit of management and scale, and also a billing boundary

**Correct matches:**

- Item 1, Resource group: Choice 1, A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
- Item 2, Subscription: Choice 4, A logical container that is a unit of management and scale, and also a billing boundary
- Item 3, Management group: Choice 2, A container used to manage access, policy, and compliance across multiple subscriptions
- Item 4, Resource tag: Choice 3, Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce

## Question 44/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

**Options:**

1. An application service principal with a client secret held in application configuration
2. A system-assigned managed identity on each virtual machine
3. A single privileged user account granted the Storage Blob Data Contributor role
4. A user-assigned managed identity shared by the virtual machines

**Correct answer:** Select option 4.

- Option 4: A user-assigned managed identity shared by the virtual machines

**Note:** Repeat of 29/60.

## Question 45/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the hybrid connectivity option to the scenario it fits.

**Items:**

1. ExpressRoute
2. Point-to-site VPN
3. Site-to-site VPN
4. ExpressRoute with VPN failover

**Choices:**

1. A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet
2. A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
3. An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
4. A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails

**Correct matches:**

- Item 1, ExpressRoute: Choice 1, A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet
- Item 2, Point-to-site VPN: Choice 2, A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
- Item 3, Site-to-site VPN: Choice 3, An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
- Item 4, ExpressRoute with VPN failover: Choice 4, A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails

## Question 46/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the data platform service to the role it plays.

**Items:**

1. Azure Synapse Analytics
2. Azure Data Factory
3. Azure Stream Analytics
4. Azure Data Lake Storage

**Choices:**

1. Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
2. Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse
3. Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores
4. Identifies patterns in streamed video and sensor data before the results are visualized

**Correct matches:**

- Item 1, Azure Synapse Analytics: Choice 2, Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse
- Item 2, Azure Data Factory: Choice 3, Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores
- Item 3, Azure Stream Analytics: Choice 4, Identifies patterns in streamed video and sensor data before the results are visualized
- Item 4, Azure Data Lake Storage: Choice 1, Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics

## Question 47/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure network security service to its purpose.

**Items:**

1. Web Application Firewall
2. Azure Firewall
3. Network security group
4. Azure Private Link

**Choices:**

1. Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
2. A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
3. Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
4. A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both

**Correct matches:**

- Item 1, Web Application Firewall: Choice 1, Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Item 2, Azure Firewall: Choice 2, A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Item 3, Network security group: Choice 4, A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Item 4, Azure Private Link: Choice 3, Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure

**Note:** Repeat of 13/60.

## Question 48/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the compute or integration service to the requirement it satisfies.

**Items:**

1. Azure Logic Apps
2. Virtual machine scale sets
3. Azure Batch
4. Azure Functions

**Choices:**

1. Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
2. Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
3. Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
4. Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule

**Correct matches:**

- Item 1, Azure Logic Apps: Choice 3, Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Item 2, Virtual machine scale sets: Choice 4, Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Item 3, Azure Batch: Choice 2, Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Item 4, Azure Functions: Choice 1, Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse

**Note:** Repeat of 23/60.

## Question 49/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** In the vCore-based purchasing model, which Azure SQL Database service tier is described as designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

**Options:**

1. General Purpose
2. Business Critical
3. Standard
4. Basic

**Correct answer:** Select option 2.

- Option 2: Business Critical

**Note:** Repeat of 33/60.

## Question 50/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Always On Failover Cluster Instance protects at the instance level, while Always On availability groups and log shipping protect at the database level.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

## Question 51/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which workloads can be protected by Azure Backup as presented in the course?

**Options:**

1. Continuous, near real-time replication of an Azure VM to a secondary region for regional failover
2. On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent
3. Azure Files shares and Azure Managed Disks
4. SQL Server and SAP HANA databases running in Azure virtual machines

**Correct answer:** Select options 2, 3 and 4.

- Option 2: On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent
- Option 3: Azure Files shares and Azure Managed Disks
- Option 4: SQL Server and SAP HANA databases running in Azure virtual machines

## Question 52/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** How is an Azure landing zone described in the course?

**Options:**

1. A billing container that groups subscriptions for chargeback reporting
2. A migration tool that discovers and assesses on-premises servers before a move to Azure
3. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity
4. A vault that stores recovery points for Azure and hybrid workloads

**Correct answer:** Select option 3.

- Option 3: An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

**Note:** Repeat of 3/60.

## Question 53/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure virtual machine family to the workload it is optimized for.

**Items:**

1. B family
2. E family
3. L family
4. N family

**Choices:**

1. Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
2. GPU-accelerated work such as AI model training, inference, and immersive visualization
3. Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
4. Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers

**Correct matches:**

- Item 1, B family: Choice 4, Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers
- Item 2, E family: Choice 1, Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
- Item 3, L family: Choice 3, Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
- Item 4, N family: Choice 2, GPU-accelerated work such as AI model training, inference, and immersive visualization

**Note:** Repeat of 59/60 in set AZ305-2.

## Question 54/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the monitoring or identity-governance capability to its description.

**Items:**

1. Log Analytics workspace
2. Access reviews
3. Microsoft Entra ID Protection
4. Azure Monitor

**Choices:**

1. A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
2. Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights
3. Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
4. Recurring review of group memberships, application access, and role assignments so that only the right people keep access

**Correct matches:**

- Item 1, Log Analytics workspace: Choice 1, A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
- Item 2, Access reviews: Choice 4, Recurring review of group memberships, application access, and role assignments so that only the right people keep access
- Item 3, Microsoft Entra ID Protection: Choice 3, Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
- Item 4, Azure Monitor: Choice 2, Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights

## Question 55/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which statements about just-in-time (JIT) network access are accurate?

**Options:**

1. Management ports stay blocked until access is requested and approved
2. It permanently opens RDP and SSH to the corporate IP range
3. It works only with ports 3389 and 22
4. It integrates with network security groups and Azure Firewall

**Correct answer:** Select options 1 and 4.

- Option 1: Management ports stay blocked until access is requested and approved
- Option 4: It integrates with network security groups and Azure Firewall

## Question 56/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

**Note:** Repeat of 14/60. Flag for the question bank: Hyperscale serverless support.

## Question 57/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**

1. Locally redundant storage (LRS)
2. Geo-zone-redundant storage (GZRS)
3. Geo-redundant storage (GRS)
4. Zone-redundant storage (ZRS)

**Choices:**

1. A region-wide outage in the primary region, by replicating to a secondary region
2. A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
3. An entire datacenter or availability zone in the primary region becoming unavailable
4. A node within a single datacenter becoming unavailable

**Correct matches:**

- Item 1, Locally redundant storage (LRS): Choice 4, A node within a single datacenter becoming unavailable
- Item 2, Geo-zone-redundant storage (GZRS): Choice 2, A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- Item 3, Geo-redundant storage (GRS): Choice 1, A region-wide outage in the primary region, by replicating to a secondary region
- Item 4, Zone-redundant storage (ZRS): Choice 3, An entire datacenter or availability zone in the primary region becoming unavailable

**Note:** Repeat of 32/60.

## Question 58/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Microsoft Entra capability to the requirement it addresses.

**Items:**

1. Microsoft Entra ID
2. Microsoft Entra B2B
3. Conditional Access
4. Microsoft Entra External ID (external tenant)

**Choices:**

1. Bring signals together into if-then policy decisions that allow or block access, or require MFA
2. Provide identity and access management for employees in a cloud or hybrid environment
3. Control how customers sign up, sign in, and manage their profiles in your applications
4. Collaborate securely with guest users and external business partners such as suppliers and vendors

**Correct matches:**

- Item 1, Microsoft Entra ID: Choice 2, Provide identity and access management for employees in a cloud or hybrid environment
- Item 2, Microsoft Entra B2B: Choice 4, Collaborate securely with guest users and external business partners such as suppliers and vendors
- Item 3, Conditional Access: Choice 1, Bring signals together into if-then policy decisions that allow or block access, or require MFA
- Item 4, Microsoft Entra External ID (external tenant): Choice 3, Control how customers sign up, sign in, and manage their profiles in your applications

**Note:** Repeat of 41/60. The Conditional Access choice is worded "allow or block access, or require MFA" here and "allow access, block access, or require MFA" at 41/60.

## Question 59/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A customer is designing their Azure management group hierarchy for the first time. Which approach matches the design guidance given in the governance module?

**Options:**

1. Skip management groups and apply all policy and role assignments directly to each resource group
2. Mirror the full organizational chart, creating a nested management group for every team
3. Create one management group per resource so that policy can be targeted precisely
4. Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group

**Correct answer:** Select option 4.

- Option 4: Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group

## Question 60/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A production workload needs outbound-only internet connectivity that remains available if a single availability zone fails, supports IPv6 addressing, and produces flow logs for traffic analysis. Which option should you recommend?

**Options:**

1. A public load balancer with outbound rules
2. A Standard NAT gateway
3. An instance-level public IP address on each virtual machine
4. A StandardV2 NAT gateway

**Correct answer:** Select option 4.

- Option 4: A StandardV2 NAT gateway

**Note:** Flag for the question bank: StandardV2 NAT gateway capabilities. Related to 2/60.

