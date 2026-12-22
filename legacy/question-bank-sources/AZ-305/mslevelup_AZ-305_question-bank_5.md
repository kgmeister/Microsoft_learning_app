# MS Level Up AZ-305 Practice Set 5: Question Bank

## Header

**Exam:** AZ-305 (set 5, 60 questions, 1 point each)

**Source of answers:** Answers were worked out from Microsoft documentation and the course wording during the study session. The portal showed no per-question key, but the results screen for this set showed full marks, so every answer below is confirmed correct as submitted.

**Option numbering:** Positional, top to bottom in on-screen order, starting at 1. The portal shows no option labels. For matching questions, items and choices are numbered separately. Choices are numbered in on-screen reading order (left to right, then top to bottom). Typographic quotes and apostrophes are written as straight ASCII characters. No portal typos were seen.

**Case studies:** None. Question 2/60 names Contoso, but its scenario is standalone, so there is no shared case-study section.

**Repeat pairs within this set (same text, options or items reordered):**

- 1/60 and 43/60
- 3/60 and 30/60
- 10/60 and 37/60
- 12/60 and 50/60
- 18/60 and 38/60
- 20/60 and 29/60
- 21/60 and 54/60
- 23/60 and 56/60
- 25/60 and 47/60
- 27/60 and 44/60
- 33/60 and 36/60
- 48/60 and 49/60
- 53/60 and 57/60

**Repeats from other sets (same statement or matching):** 3/60 and 30/60 (AZ305-3 3/60, AZ305-4 1/60), 8/60 (AZ305-2 18/60), 10/60 and 37/60 (AZ305-4 3/60), 24/60 (AZ305-3 2/60), 31/60 (AZ305-3 1/60), 39/60 (AZ305-3 42/60, AZ305-4 40/60), 40/60 (AZ305-2 59/60), 46/60 (AZ305-1 1/60).

**Related but not repeats:** 4/60 and 16/60 and 24/60 (NAT gateway), 32/60 and 35/60 (Azure Bastion), 14/60 and 25/60 (ExpressRoute).

**Multi-select questions where the portal states no selection count** (counts are determined from the content and confirmed by the full marks result): 5/60, 21/60, 24/60, 31/60, 32/60, 34/60, 35/60, 39/60, 41/60, 45/60, 54/60, 55/60, 59/60.

**Items flagged during the session, all resolved by the full marks result:**

- 16/60 and 24/60: StandardV2 NAT gateway capabilities (zone redundancy, IPv6, flow logs)
- 19/60: container-level versus account or version-level immutability
- 23/60 and 56/60: serverless compute tier in the Hyperscale service tier
- 39/60: NFS soft delete excluded, per the earlier portal key
- 51/60: Service Bus queue size limit versus Azure Queue Storage
- 59/60: block legacy authentication as a Conditional Access outcome

---

## Question 1/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Microsoft Entra capability to the requirement it addresses.

**Items:**

1. Conditional Access
2. Microsoft Entra B2B
3. Microsoft Entra ID
4. Microsoft Entra External ID (external tenant)

**Choices:**

1. Bring signals together into if-then policy decisions that allow or block access, or require MFA
2. Control how customers sign up, sign in, and manage their profiles in your applications
3. Collaborate securely with guest users and external business partners such as suppliers and vendors
4. Provide identity and access management for employees in a cloud or hybrid environment

**Correct matches:**

- Item 1, Conditional Access: Choice 1, Bring signals together into if-then policy decisions that allow or block access, or require MFA
- Item 2, Microsoft Entra B2B: Choice 3, Collaborate securely with guest users and external business partners such as suppliers and vendors
- Item 3, Microsoft Entra ID: Choice 4, Provide identity and access management for employees in a cloud or hybrid environment
- Item 4, Microsoft Entra External ID (external tenant): Choice 2, Control how customers sign up, sign in, and manage their profiles in your applications

**Note:** The Conditional Access choice reads "allow or block access, or require MFA" here and "allow access, block access, or require MFA" in 43/60. Map by meaning.

---

## Question 2/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** Contoso wants to lift and shift an on-premises SQL Server estate to Azure without redesigning its applications. The workload depends on SQL Server Agent, common language runtime (CLR), Database Mail, and distributed transactions, and the team does not want to patch an operating system. Which deployment option should you recommend?

**Options:**

1. Azure Cosmos DB for NoSQL
2. Azure SQL Database, single database
3. Azure SQL Managed Instance
4. SQL Server on Azure Virtual Machines

**Correct answer:** Select option 3.

- Option 3: Azure SQL Managed Instance

---

## Question 3/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** How is an Azure landing zone described in the course?

**Options:**

1. A billing container that groups subscriptions for chargeback reporting
2. A migration tool that discovers and assesses on-premises servers before a move to Azure
3. A vault that stores recovery points for Azure and hybrid workloads
4. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

**Correct answer:** Select option 4.

- Option 4: An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

---

## Question 4/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** An Azure NAT gateway permits unsolicited inbound connections from the internet, provided a network security group rule allows them.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 5/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which endpoint types can be added to an Azure Traffic Manager profile?

**Options:**

1. External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure
2. Nested endpoints that reference a child Traffic Manager profile
3. Private endpoints exposed through Azure Private Link
4. Azure endpoints for services hosted in Azure, such as web apps and public IP address resources

**Correct answer:** Select options 1, 2 and 4.

- Option 1: External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure
- Option 2: Nested endpoints that reference a child Traffic Manager profile
- Option 4: Azure endpoints for services hosted in Azure, such as web apps and public IP address resources

---

## Question 6/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** System routes that Azure creates in a subnet route table can be edited directly after they are created.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 7/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** An offline database migration keeps live data continuously synchronized so that you can cut over to Azure at any time.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 8/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** The Basic tier of Azure Service Bus supports both queues and topics with subscriptions.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 9/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Traffic Manager routing method to the requirement it meets.

**Items:**

1. Weighted
2. Geographic
3. Priority
4. Performance

**Choices:**

1. Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable
2. Split traffic across endpoints using weight coefficients
3. Return the endpoint with the lowest measured network latency for the user's IP address range
4. Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs

**Correct matches:**

- Item 1, Weighted: Choice 2, Split traffic across endpoints using weight coefficients
- Item 2, Geographic: Choice 4, Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs
- Item 3, Priority: Choice 1, Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable
- Item 4, Performance: Choice 3, Return the endpoint with the lowest measured network latency for the user's IP address range

---

## Question 10/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

**Options:**

1. A system-assigned managed identity on each virtual machine
2. An application service principal with a client secret held in application configuration
3. A single privileged user account granted the Storage Blob Data Contributor role
4. A user-assigned managed identity shared by the virtual machines

**Correct answer:** Select option 4.

- Option 4: A user-assigned managed identity shared by the virtual machines

---

## Question 11/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A customer is designing their Azure management group hierarchy for the first time. Which approach matches the design guidance given in the governance module?

**Options:**

1. Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group
2. Mirror the full organizational chart, creating a nested management group for every team
3. Create one management group per resource so that policy can be targeted precisely
4. Skip management groups and apply all policy and role assignments directly to each resource group

**Correct answer:** Select option 1.

- Option 1: Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group

---

## Question 12/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure network security service to its purpose.

**Items:**

1. Network security group
2. Web Application Firewall
3. Azure Private Link
4. Azure Firewall

**Choices:**

1. Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
2. A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
3. A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
4. Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10

**Correct matches:**

- Item 1, Network security group: Choice 3, A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Item 2, Web Application Firewall: Choice 4, Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Item 3, Azure Private Link: Choice 1, Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- Item 4, Azure Firewall: Choice 2, A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols

---

## Question 13/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Always On Failover Cluster Instance protects at the instance level, while Always On availability groups and log shipping protect at the database level.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

---

## Question 14/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the hybrid connectivity option to the scenario it fits.

**Items:**

1. ExpressRoute with VPN failover
2. Point-to-site VPN
3. ExpressRoute
4. Site-to-site VPN

**Choices:**

1. An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
2. A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
3. A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails
4. A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet

**Correct matches:**

- Item 1, ExpressRoute with VPN failover: Choice 3, A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails
- Item 2, Point-to-site VPN: Choice 2, A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
- Item 3, ExpressRoute: Choice 4, A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet
- Item 4, Site-to-site VPN: Choice 1, An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway

---

## Question 15/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Azure Cosmos DB for Table and Azure Table Storage share the same table data model and expose the same create, delete, update, and query operations through their SDKs.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

---

## Question 16/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A production workload needs outbound-only internet connectivity that remains available if a single availability zone fails, supports IPv6 addressing, and produces flow logs for traffic analysis. Which option should you recommend?

**Options:**

1. A public load balancer with outbound rules
2. An instance-level public IP address on each virtual machine
3. A StandardV2 NAT gateway
4. A Standard NAT gateway

**Correct answer:** Select option 3.

- Option 3: A StandardV2 NAT gateway

**Note:** StandardV2 NAT gateway adds zone redundancy, IPv6 support, and flow logs over the Standard SKU.

---

## Question 17/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the data platform service to the role it plays.

**Items:**

1. Azure Stream Analytics
2. Azure Data Factory
3. Azure Data Lake Storage
4. Azure Synapse Analytics

**Choices:**

1. Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse
2. Identifies patterns in streamed video and sensor data before the results are visualized
3. Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
4. Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores

**Correct matches:**

- Item 1, Azure Stream Analytics: Choice 2, Identifies patterns in streamed video and sensor data before the results are visualized
- Item 2, Azure Data Factory: Choice 4, Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores
- Item 3, Azure Data Lake Storage: Choice 3, Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
- Item 4, Azure Synapse Analytics: Choice 1, Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse

---

## Question 18/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the compute or integration service to the requirement it satisfies.

**Items:**

1. Azure Batch
2. Azure Functions
3. Azure Logic Apps
4. Virtual machine scale sets

**Choices:**

1. Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
2. Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
3. Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
4. Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes

**Correct matches:**

- Item 1, Azure Batch: Choice 4, Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Item 2, Azure Functions: Choice 3, Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Item 3, Azure Logic Apps: Choice 1, Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Item 4, Virtual machine scale sets: Choice 2, Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule

---

## Question 19/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Immutable blob storage policies are configured at the container level and apply to all objects within that container.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

**Note:** Course wording states container-level scope. Immutability can also be scoped at the account level or blob-version level, but the course statement is True.

---

## Question 20/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**

1. Zone-redundant storage (ZRS)
2. Geo-redundant storage (GRS)
3. Geo-zone-redundant storage (GZRS)
4. Locally redundant storage (LRS)

**Choices:**

1. A node within a single datacenter becoming unavailable
2. A region-wide outage in the primary region, by replicating to a secondary region
3. An entire datacenter or availability zone in the primary region becoming unavailable
4. A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

**Correct matches:**

- Item 1, Zone-redundant storage (ZRS): Choice 3, An entire datacenter or availability zone in the primary region becoming unavailable
- Item 2, Geo-redundant storage (GRS): Choice 2, A region-wide outage in the primary region, by replicating to a secondary region
- Item 3, Geo-zone-redundant storage (GZRS): Choice 4, A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- Item 4, Locally redundant storage (LRS): Choice 1, A node within a single datacenter becoming unavailable

---

## Question 21/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** What does a Log Analytics workspace provide?

**Options:**

1. A geographic location for the storage of collected log data
2. Automatic replication of collected log data to every Azure region
3. A scope for configuring settings such as pricing tier, retention, and data capping
4. Data isolation, so that different users can be granted different access rights

**Correct answer:** Select options 1, 3 and 4.

- Option 1: A geographic location for the storage of collected log data
- Option 3: A scope for configuring settings such as pricing tier, retention, and data capping
- Option 4: Data isolation, so that different users can be granted different access rights

---

## Question 22/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the messaging or eventing service to the scenario it best fits.

**Items:**

1. Azure Service Bus topic
2. Azure Event Hubs
3. Azure Event Grid
4. Azure Service Bus queue

**Choices:**

1. Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message
2. Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
3. A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
4. Millions of camera and sensor events per second are streamed for real-time analysis and later storage

**Correct matches:**

- Item 1, Azure Service Bus topic: Choice 1, Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message
- Item 2, Azure Event Hubs: Choice 4, Millions of camera and sensor events per second are streamed for real-time analysis and later storage
- Item 3, Azure Event Grid: Choice 3, A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
- Item 4, Azure Service Bus queue: Choice 2, Orders must be buffered during a festival sale spike so that exactly one consumer processes each order

---

## Question 23/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

**Note:** Hyperscale serverless was preview-only in older documentation. The course states availability, so True.

---

## Question 24/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which capabilities does the StandardV2 NAT gateway SKU add over the Standard SKU?

**Options:**

1. Zone redundancy across all availability zones in a region
2. Removal of the requirement for any public IP address
3. Flow log support for outbound traffic analysis
4. Support for unsolicited inbound connections from the internet

**Correct answer:** Select options 1 and 3.

- Option 1: Zone redundancy across all availability zones in a region
- Option 3: Flow log support for outbound traffic analysis

**Note:** IPv6 support is also a StandardV2 capability but is not offered as an option here.

---

## Question 25/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 26/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match each Azure governance construct to its purpose.

**Items:**

1. Management group
2. Resource group
3. Subscription
4. Resource tag

**Choices:**

1. A logical container that is a unit of management and scale, and also a billing boundary
2. A container used to manage access, policy, and compliance across multiple subscriptions
3. A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
4. Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce

**Correct matches:**

- Item 1, Management group: Choice 2, A container used to manage access, policy, and compliance across multiple subscriptions
- Item 2, Resource group: Choice 3, A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
- Item 3, Subscription: Choice 1, A logical container that is a unit of management and scale, and also a billing boundary
- Item 4, Resource tag: Choice 4, Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce

---

## Question 27/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** In the vCore-based purchasing model, which Azure SQL Database service tier is designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

**Options:**

1. Basic
2. Business Critical
3. Standard
4. General Purpose

**Correct answer:** Select option 2.

- Option 2: Business Critical

---

## Question 28/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A customer must move 200 TB of archive data into Azure as a one-time bulk transfer from a site with very limited WAN bandwidth. Which data migration path should you recommend?

**Options:**

1. ExpressRoute
2. Site-to-site VPN
3. Public internet transfer
4. Azure Data Box

**Correct answer:** Select option 4.

- Option 4: Azure Data Box

---

## Question 29/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**

1. Geo-redundant storage (GRS)
2. Locally redundant storage (LRS)
3. Geo-zone-redundant storage (GZRS)
4. Zone-redundant storage (ZRS)

**Choices:**

1. A region-wide outage in the primary region, by replicating to a secondary region
2. An entire datacenter or availability zone in the primary region becoming unavailable
3. A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
4. A node within a single datacenter becoming unavailable

**Correct matches:**

- Item 1, Geo-redundant storage (GRS): Choice 1, A region-wide outage in the primary region, by replicating to a secondary region
- Item 2, Locally redundant storage (LRS): Choice 4, A node within a single datacenter becoming unavailable
- Item 3, Geo-zone-redundant storage (GZRS): Choice 3, A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- Item 4, Zone-redundant storage (ZRS): Choice 2, An entire datacenter or availability zone in the primary region becoming unavailable

---

## Question 30/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** How is an Azure landing zone described in the course?

**Options:**

1. A billing container that groups subscriptions for chargeback reporting
2. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity
3. A vault that stores recovery points for Azure and hybrid workloads
4. A migration tool that discovers and assesses on-premises servers before a move to Azure

**Correct answer:** Select option 2.

- Option 2: An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

---

## Question 31/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which advantages does Azure Virtual WAN add over a self-managed hub-spoke topology?

**Options:**

1. Branch-to-Azure and branch-to-branch connectivity
2. Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
3. Full-meshed hubs among Azure virtual networks
4. Removal of any need for on-premises VPN devices or ExpressRoute circuits

**Correct answer:** Select options 1, 2 and 3.

- Option 1: Branch-to-Azure and branch-to-branch connectivity
- Option 2: Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
- Option 3: Full-meshed hubs among Azure virtual networks

---

## Question 32/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which statements about Azure Bastion are accurate?

**Options:**

1. It inspects HTTP traffic and blocks OWASP Top 10 attacks
2. It removes the need for network security groups anywhere in the virtual network
3. It removes the need to expose RDP and SSH public IP addresses on your virtual machines
4. It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS

**Correct answer:** Select options 3 and 4.

- Option 3: It removes the need to expose RDP and SSH public IP addresses on your virtual machines
- Option 4: It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS

---

## Question 33/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the cloud migration strategy to the business driver that leads to it.

**Items:**

1. Rehost
2. Replatform
3. Retire
4. Rearchitect

**Choices:**

1. PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
2. Minimal business disruption is required and no modernization is planned in the near future
3. Architecture changes are needed to unlock cloud-native capabilities
4. The workload is redundant or low value and should be decommissioned

**Correct matches:**

- Item 1, Rehost: Choice 2, Minimal business disruption is required and no modernization is planned in the near future
- Item 2, Replatform: Choice 1, PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Item 3, Retire: Choice 4, The workload is redundant or low value and should be decommissioned
- Item 4, Rearchitect: Choice 3, Architecture changes are needed to unlock cloud-native capabilities

---

## Question 34/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which practices are recommended when designing an Azure Key Vault solution?

**Options:**

1. Separate key vaults by application, because a vault defines a security boundary
2. Turn on soft delete and purge protection
3. Restrict access with the vault firewall and virtual network service endpoints, granting least privilege
4. Grant every developer the Owner role on the production vault so that deployments never block

**Correct answer:** Select options 1, 2 and 3.

- Option 1: Separate key vaults by application, because a vault defines a security boundary
- Option 2: Turn on soft delete and purge protection
- Option 3: Restrict access with the vault firewall and virtual network service endpoints, granting least privilege

---

## Question 35/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** When should you recommend Azure Bastion?

**Options:**

1. When you want to stop exposing public IP addresses for RDP and SSH on your VMs
2. When public web applications need protection from OWASP Top 10 vulnerabilities
3. When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS
4. When administrators need to reach virtual machines across multiple peered virtual networks

**Correct answer:** Select options 1, 3 and 4.

- Option 1: When you want to stop exposing public IP addresses for RDP and SSH on your VMs
- Option 3: When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS
- Option 4: When administrators need to reach virtual machines across multiple peered virtual networks

---

## Question 36/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the cloud migration strategy to the business driver that leads to it.

**Items:**

1. Retire
2. Rehost
3. Replatform
4. Rearchitect

**Choices:**

1. Minimal business disruption is required and no modernization is planned in the near future
2. PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
3. The workload is redundant or low value and should be decommissioned
4. Architecture changes are needed to unlock cloud-native capabilities

**Correct matches:**

- Item 1, Retire: Choice 3, The workload is redundant or low value and should be decommissioned
- Item 2, Rehost: Choice 1, Minimal business disruption is required and no modernization is planned in the near future
- Item 3, Replatform: Choice 2, PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Item 4, Rearchitect: Choice 4, Architecture changes are needed to unlock cloud-native capabilities

---

## Question 37/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

**Options:**

1. A user-assigned managed identity shared by the virtual machines
2. A single privileged user account granted the Storage Blob Data Contributor role
3. A system-assigned managed identity on each virtual machine
4. An application service principal with a client secret held in application configuration

**Correct answer:** Select option 1.

- Option 1: A user-assigned managed identity shared by the virtual machines

---

## Question 38/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the compute or integration service to the requirement it satisfies.

**Items:**

1. Azure Batch
2. Azure Logic Apps
3. Azure Functions
4. Virtual machine scale sets

**Choices:**

1. Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
2. Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
3. Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
4. Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse

**Correct matches:**

- Item 1, Azure Batch: Choice 1, Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Item 2, Azure Logic Apps: Choice 2, Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Item 3, Azure Functions: Choice 4, Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Item 4, Virtual machine scale sets: Choice 3, Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule

---

## Question 39/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which statements about soft delete for Azure Files are accurate?

**Options:**

1. It is enabled at the storage account level
2. The retention period is fixed at 30 days
3. It applies to NFS file shares as well as SMB file shares
4. The retention period is configurable between 1 and 365 days

**Correct answer:** Select options 1 and 4.

- Option 1: It is enabled at the storage account level
- Option 4: The retention period is configurable between 1 and 365 days

**Note:** Portal key from earlier sets: NFS is not part of the correct answer for Azure Files soft delete.

---

## Question 40/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure virtual machine family to the workload it is optimized for.

**Items:**

1. B family
2. N family
3. L family
4. E family

**Choices:**

1. Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers
2. Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
3. Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
4. GPU-accelerated work such as AI model training, inference, and immersive visualization

**Correct matches:**

- Item 1, B family: Choice 1, Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers
- Item 2, N family: Choice 4, GPU-accelerated work such as AI model training, inference, and immersive visualization
- Item 3, L family: Choice 2, Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
- Item 4, E family: Choice 3, Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics

---

## Question 41/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which statements about just-in-time (JIT) network access are accurate?

**Options:**

1. It permanently opens RDP and SSH to the corporate IP range
2. It integrates with network security groups and Azure Firewall
3. It works only with ports 3389 and 22
4. Management ports stay blocked until access is requested and approved

**Correct answer:** Select options 2 and 4.

- Option 2: It integrates with network security groups and Azure Firewall
- Option 4: Management ports stay blocked until access is requested and approved

---

## Question 42/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A large enterprise application has its database, web front end, and networking managed by three different teams, each with its own security, compliance, and deployment lifecycle. Which resource group design should you recommend?

**Options:**

1. No resource groups at all, applying role assignments directly to each resource
2. Separate resource groups per component, so access control, governance, and deployment stay independent
3. One resource group per Azure region, regardless of which team owns the component
4. A single resource group holding every resource, for simpler monitoring and clean-up

**Correct answer:** Select option 2.

- Option 2: Separate resource groups per component, so access control, governance, and deployment stay independent

---

## Question 43/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Microsoft Entra capability to the requirement it addresses.

**Items:**

1. Microsoft Entra B2B
2. Microsoft Entra ID
3. Conditional Access
4. Microsoft Entra External ID (external tenant)

**Choices:**

1. Control how customers sign up, sign in, and manage their profiles in your applications
2. Collaborate securely with guest users and external business partners such as suppliers and vendors
3. Provide identity and access management for employees in a cloud or hybrid environment
4. Bring signals together into if-then policy decisions that allow access, block access, or require MFA

**Correct matches:**

- Item 1, Microsoft Entra B2B: Choice 2, Collaborate securely with guest users and external business partners such as suppliers and vendors
- Item 2, Microsoft Entra ID: Choice 3, Provide identity and access management for employees in a cloud or hybrid environment
- Item 3, Conditional Access: Choice 4, Bring signals together into if-then policy decisions that allow access, block access, or require MFA
- Item 4, Microsoft Entra External ID (external tenant): Choice 1, Control how customers sign up, sign in, and manage their profiles in your applications

**Note:** The Conditional Access choice is worded slightly differently from 1/60. See the note on 1/60.

---

## Question 44/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** In the vCore-based purchasing model, which Azure SQL Database service tier is described as designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

**Options:**

1. Basic
2. General Purpose
3. Standard
4. Business Critical

**Correct answer:** Select option 4.

- Option 4: Business Critical

---

## Question 45/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which situations are presented as good fits for Azure Container Instances (ACI)?

**Options:**

1. A large microservices platform that needs automatic cluster node and pod scaling
2. Rapidly provisioned development, test, or proof-of-concept environments
3. Short-lived processes such as scheduled batch or ETL jobs
4. Burst capacity that overflows from Azure Kubernetes Service

**Correct answer:** Select options 2, 3 and 4.

- Option 2: Rapidly provisioned development, test, or proof-of-concept environments
- Option 3: Short-lived processes such as scheduled batch or ETL jobs
- Option 4: Burst capacity that overflows from Azure Kubernetes Service

---

## Question 46/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Files storage tier to the workload it suits.

**Items:**

1. Transaction optimized
2. Premium
3. Cool
4. Hot

**Choices:**

1. HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications
2. Cost-efficient HDD-backed storage optimized for online archive scenarios
3. HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
4. SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting

**Correct matches:**

- Item 1, Transaction optimized: Choice 1, HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications
- Item 2, Premium: Choice 4, SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting
- Item 3, Cool: Choice 2, Cost-efficient HDD-backed storage optimized for online archive scenarios
- Item 4, Hot: Choice 3, HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync

---

## Question 47/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 48/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Migrate tool to its usage.

**Items:**

1. Database Assessment
2. Server Assessment
3. Web App Assessment
4. Data Box

**Choices:**

1. Assesses on-premises web apps and migrates them to Azure
2. Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
3. Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
4. Moves large amounts of offline data to Azure

**Correct matches:**

- Item 1, Database Assessment: Choice 2, Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Item 2, Server Assessment: Choice 3, Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Item 3, Web App Assessment: Choice 1, Assesses on-premises web apps and migrates them to Azure
- Item 4, Data Box: Choice 4, Moves large amounts of offline data to Azure

---

## Question 49/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure Migrate tool to its usage.

**Items:**

1. Data Box
2. Database Assessment
3. Web App Assessment
4. Server Assessment

**Choices:**

1. Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
2. Assesses on-premises web apps and migrates them to Azure
3. Moves large amounts of offline data to Azure
4. Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs

**Correct matches:**

- Item 1, Data Box: Choice 3, Moves large amounts of offline data to Azure
- Item 2, Database Assessment: Choice 4, Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Item 3, Web App Assessment: Choice 2, Assesses on-premises web apps and migrates them to Azure
- Item 4, Server Assessment: Choice 1, Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure

---

## Question 50/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the Azure network security service to its purpose.

**Items:**

1. Network security group
2. Azure Firewall
3. Azure Private Link
4. Web Application Firewall

**Choices:**

1. A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
2. Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
3. A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
4. Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure

**Correct matches:**

- Item 1, Network security group: Choice 3, A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Item 2, Azure Firewall: Choice 1, A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Item 3, Azure Private Link: Choice 4, Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- Item 4, Web Application Firewall: Choice 2, Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10

---

## Question 51/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** An application must hold more than 80 GB of queued messages, must track processing progress for an individual message so that a second worker can resume if the first one crashes, and requires server-side logs of all transactions executed against the queue. Which service should you recommend?

**Options:**

1. Azure Queue Storage
2. Azure Service Bus queue on the Premium tier
3. Azure Event Hubs
4. Azure Event Grid custom topic

**Correct answer:** Select option 1.

- Option 1: Azure Queue Storage

**Note:** Service Bus queue size tops out at 80 GB. Azure Queue Storage is the option that exceeds it.

---

## Question 52/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the data classification to the Azure storage service used for it.

**Items:**

1. Azure Cosmos DB
2. Azure Files
3. Azure Blob Storage
4. Azure SQL Database

**Choices:**

1. Semi-structured data such as JSON documents whose fields differ from one record to the next
2. SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
3. Structured relational data with a fixed shared schema of tables, rows, columns, and keys
4. Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema

**Correct matches:**

- Item 1, Azure Cosmos DB: Choice 1, Semi-structured data such as JSON documents whose fields differ from one record to the next
- Item 2, Azure Files: Choice 2, SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
- Item 3, Azure Blob Storage: Choice 4, Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema
- Item 4, Azure SQL Database: Choice 3, Structured relational data with a fixed shared schema of tables, rows, columns, and keys

---

## Question 53/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 54/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** What does a Log Analytics workspace provide?

**Options:**

1. A scope for configuring settings such as pricing tier, retention, and data capping
2. Automatic replication of collected log data to every Azure region
3. A geographic location for the storage of collected log data
4. Data isolation, so that different users can be granted different access rights

**Correct answer:** Select options 1, 3 and 4.

- Option 1: A scope for configuring settings such as pricing tier, retention, and data capping
- Option 3: A geographic location for the storage of collected log data
- Option 4: Data isolation, so that different users can be granted different access rights

---

## Question 55/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Which workloads can be protected by Azure Backup as presented in the course?

**Options:**

1. Azure Files shares and Azure Managed Disks
2. SQL Server and SAP HANA databases running in Azure virtual machines
3. On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent
4. Continuous, near real-time replication of an Azure VM to a secondary region for regional failover

**Correct answer:** Select options 1, 2 and 3.

- Option 1: Azure Files shares and Azure Managed Disks
- Option 2: SQL Server and SAP HANA databases running in Azure virtual machines
- Option 3: On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent

---

## Question 56/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

**Options:**

1. True
2. False

**Correct answer:** Select option 1.

- Option 1: True

---

## Question 57/60

**Type:** single-select (true/false)  
**Instruction:** Select the correct response:  
**Question:** Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

**Options:**

1. True
2. False

**Correct answer:** Select option 2.

- Option 2: False

---

## Question 58/60

**Type:** matching  
**Instruction:** Match each item to a choice:  
**Question:** Match the monitoring or identity-governance capability to its description.

**Items:**

1. Microsoft Entra ID Protection
2. Access reviews
3. Log Analytics workspace
4. Azure Monitor

**Choices:**

1. Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
2. A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
3. Recurring review of group memberships, application access, and role assignments so that only the right people keep access
4. Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights

**Correct matches:**

- Item 1, Microsoft Entra ID Protection: Choice 1, Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
- Item 2, Access reviews: Choice 3, Recurring review of group memberships, application access, and role assignments so that only the right people keep access
- Item 3, Log Analytics workspace: Choice 2, A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
- Item 4, Azure Monitor: Choice 4, Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights

---

## Question 59/60

**Type:** multi-select  
**Instruction:** Select the correct response(s):  
**Question:** Under the Zero Trust guidance, which controls can be required once conditions such as user and role, device compliance, location, and client app have been evaluated?

**Options:**

1. Require multifactor authentication
2. Permanently disable multifactor authentication for trusted office locations
3. Force a password reset
4. Block legacy authentication

**Correct answer:** Select options 1, 3 and 4.

- Option 1: Require multifactor authentication
- Option 3: Force a password reset
- Option 4: Block legacy authentication

**Note:** Blocking legacy authentication is a block-access outcome scoped by the client app condition. The number of correct options is not stated on screen.

---

## Question 60/60

**Type:** single-select  
**Instruction:** Select the correct response:  
**Question:** A regional web application requires Layer 7 load balancing with TLS termination, URL path-based routing to different backend pools, and protection against SQL injection and cross-site scripting. Which service should you recommend?

**Options:**

1. Azure Load Balancer
2. Azure Application Gateway with Web Application Firewall
3. Azure Traffic Manager
4. Azure NAT Gateway

**Correct answer:** Select option 2.

- Option 2: Azure Application Gateway with Web Application Firewall

---

