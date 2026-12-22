# MS Level Up AZ-305 Practice Set 4: Question Bank

## Header

**Exam:** AZ-305 (set 4, 60 questions)

**Source of answers:** My own, determined from Microsoft documentation and exam logic. The one exception is Question 40/60, where the portal answer key was shown and is recorded verbatim. The portal key wins over my answer.

**Option numbering:** Positional, top to bottom in on-screen order, starting at 1. For matching questions, items and choices are numbered separately. Choices are numbered in on-screen reading order (left to right, then top to bottom).

### Repeat pairs (mapped by option text, not position)

- 1/60 and 22/60 (Azure landing zone)
- 2/60 and 46/60 (migration strategy to business driver)
- 3/60 and 38/60 (managed identity for recycled VMs)
- 4/60 and 11/60 (Azure SQL Database Business Critical tier)
- 6/60 and 17/60 (Azure Front Door is regional, true/false)
- 9/60 and 54/60 (network security service to purpose)
- 10/60 and 45/60 (Azure Migrate tool to usage)
- 13/60 and 35/60 (Microsoft Entra capability to requirement; the Conditional Access choice text differs slightly, see each question)
- 14/60 and 23/60 (compute or integration service to requirement)
- 19/60 and 60/60 (serverless compute tier, true/false)
- 26/60 and 36/60 (ExpressRoute and public internet, true/false)
- 32/60 and 47/60 (storage redundancy to failure)
- 56/60 and 57/60 (Log Analytics workspace)

Related but not repeats: 5/60 and 7/60 (NAT gateway SKUs), 25/60 and 48/60 (Azure Bastion), 53/60 and 56/60 (Log Analytics).

Question 7/60 was shown twice. The second screenshot showed options 1 and 2 selected, matching my answer.

### Flagged items

- **5/60 and 7/60:** StandardV2 NAT gateway capabilities (zone redundancy, IPv6, flow logs). Verify against the current NAT gateway SKU comparison.
- **19/60 and 60/60:** Hyperscale serverless was preview-only in older documentation. Course text states availability, so True is most likely.
- **31/60:** Immutability can also be scoped at the account level or blob-version level. Course statement is most likely True.
- **40/60:** Portal key shows NFS soft delete is NOT part of the correct answer. My submitted answer (options 1, 2, 3) scored 0.5 out of 1.
- **34/60:** Option 2 (block legacy authentication) is technically a block-access policy scoped by the client app condition. Confirm against the key.
- **Multi-select questions where the portal states no selection count** (my counts are my own determination): 7/60, 25/60, 29/60, 34/60, 40/60, 42/60, 43/60, 48/60, 50/60, 51/60, 56/60, 57/60, 59/60.

## Shared case-study text

None. Question 21/60 is the only scenario-style question, and no shared case text was verified as identical across questions.

---

## Questions

### Question 1/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** How is an Azure landing zone described in the course?

**Options:**
1. A billing container that groups subscriptions for chargeback reporting
2. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity
3. A vault that stores recovery points for Azure and hybrid workloads
4. A migration tool that discovers and assesses on-premises servers before a move to Azure

**Correct answer:** Option 2

---

### Question 2/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the cloud migration strategy to the business driver that leads to it.

**Items:**
1. Retire
2. Replatform
3. Rearchitect
4. Rehost

**Choices:**
1. Architecture changes are needed to unlock cloud-native capabilities
2. PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
3. The workload is redundant or low value and should be decommissioned
4. Minimal business disruption is required and no modernization is planned in the near future

**Correct answer:**
- Retire: The workload is redundant or low value and should be decommissioned
- Replatform: PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Rearchitect: Architecture changes are needed to unlock cloud-native capabilities
- Rehost: Minimal business disruption is required and no modernization is planned in the near future

---

### Question 3/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

**Options:**
1. A system-assigned managed identity on each virtual machine
2. A user-assigned managed identity shared by the virtual machines
3. A single privileged user account granted the Storage Blob Data Contributor role
4. An application service principal with a client secret held in application configuration

**Correct answer:** Option 2

---

### Question 4/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** In the vCore-based purchasing model, which Azure SQL Database service tier is designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

**Options:**
1. Business Critical
2. Standard
3. General Purpose
4. Basic

**Correct answer:** Option 1

---

### Question 5/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** A production workload needs outbound-only internet connectivity that remains available if a single availability zone fails, supports IPv6 addressing, and produces flow logs for traffic analysis. Which option should you recommend?

**Options:**
1. A Standard NAT gateway
2. A public load balancer with outbound rules
3. A StandardV2 NAT gateway
4. An instance-level public IP address on each virtual machine

**Correct answer:** Option 3

**Flag for the question bank:** StandardV2 NAT gateway capabilities.

---

### Question 6/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 7/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which capabilities does the StandardV2 NAT gateway SKU add over the Standard SKU?

**Options:**
1. Flow log support for outbound traffic analysis
2. Zone redundancy across all availability zones in a region
3. Removal of the requirement for any public IP address
4. Support for unsolicited inbound connections from the internet

**Correct answer:** Options 1 and 2

**Flag for the question bank:** StandardV2 NAT gateway capabilities. No selection count stated by the portal.

---

### Question 8/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the hybrid connectivity option to the scenario it fits.

**Items:**
1. ExpressRoute with VPN failover
2. Point-to-site VPN
3. Site-to-site VPN
4. ExpressRoute

**Choices:**
1. An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
2. A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
3. A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet
4. A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails

**Correct answer:**
- ExpressRoute with VPN failover: A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails
- Point-to-site VPN: A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
- Site-to-site VPN: An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
- ExpressRoute: A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet

---

### Question 9/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure network security service to its purpose.

**Items:**
1. Azure Firewall
2. Network security group
3. Web Application Firewall
4. Azure Private Link

**Choices:**
1. Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
2. A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
3. Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
4. A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols

**Correct answer:**
- Azure Firewall: A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Network security group: A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Web Application Firewall: Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Azure Private Link: Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure

---

### Question 10/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure Migrate tool to its usage.

**Items:**
1. Server Assessment
2. Web App Assessment
3. Database Assessment
4. Data Box

**Choices:**
1. Assesses on-premises web apps and migrates them to Azure
2. Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
3. Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
4. Moves large amounts of offline data to Azure

**Correct answer:**
- Server Assessment: Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Web App Assessment: Assesses on-premises web apps and migrates them to Azure
- Database Assessment: Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Data Box: Moves large amounts of offline data to Azure

---

### Question 11/60 (Repeat of 4/60)

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** In the vCore-based purchasing model, which Azure SQL Database service tier is described as designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

**Options:**
1. Basic
2. Business Critical
3. Standard
4. General Purpose

**Correct answer:** Option 2

---

### Question 12/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure virtual machine family to the workload it is optimized for.

**Items:**
1. E family
2. B family
3. L family
4. N family

**Choices:**
1. Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
2. Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
3. GPU-accelerated work such as AI model training, inference, and immersive visualization
4. Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers

**Correct answer:**
- E family: Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
- B family: Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers
- L family: Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
- N family: GPU-accelerated work such as AI model training, inference, and immersive visualization

---

### Question 13/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Microsoft Entra capability to the requirement it addresses.

**Items:**
1. Microsoft Entra B2B
2. Conditional Access
3. Microsoft Entra External ID (external tenant)
4. Microsoft Entra ID

**Choices:**
1. Provide identity and access management for employees in a cloud or hybrid environment
2. Collaborate securely with guest users and external business partners such as suppliers and vendors
3. Bring signals together into if-then policy decisions that allow or block access, or require MFA
4. Control how customers sign up, sign in, and manage their profiles in your applications

**Correct answer:**
- Microsoft Entra B2B: Collaborate securely with guest users and external business partners such as suppliers and vendors
- Conditional Access: Bring signals together into if-then policy decisions that allow or block access, or require MFA
- Microsoft Entra External ID (external tenant): Control how customers sign up, sign in, and manage their profiles in your applications
- Microsoft Entra ID: Provide identity and access management for employees in a cloud or hybrid environment

---

### Question 14/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the compute or integration service to the requirement it satisfies.

**Items:**
1. Azure Functions
2. Azure Batch
3. Azure Logic Apps
4. Virtual machine scale sets

**Choices:**
1. Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
2. Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
3. Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
4. Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes

**Correct answer:**
- Azure Functions: Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Azure Batch: Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Azure Logic Apps: Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Virtual machine scale sets: Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule

---

### Question 15/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** Always On Failover Cluster Instance protects at the instance level, while Always On availability groups and log shipping protect at the database level.

**Options:**
1. True
2. False

**Correct answer:** Option 1 (True)

---

### Question 16/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** An application must hold more than 80 GB of queued messages, must track processing progress for an individual message so that a second worker can resume if the first one crashes, and requires server-side logs of all transactions executed against the queue. Which service should you recommend?

**Options:**
1. Azure Event Hubs
2. Azure Service Bus queue on the Premium tier
3. Azure Queue Storage
4. Azure Event Grid custom topic

**Correct answer:** Option 3

---

### Question 17/60 (Repeat of 6/60)

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 18/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure Files storage tier to the workload it suits.

**Items:**
1. Hot
2. Transaction optimized
3. Cool
4. Premium

**Choices:**
1. SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting
2. Cost-efficient HDD-backed storage optimized for online archive scenarios
3. HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
4. HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications

**Correct answer:**
- Hot: HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
- Transaction optimized: HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications
- Cool: Cost-efficient HDD-backed storage optimized for online archive scenarios
- Premium: SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting

---

### Question 19/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

**Options:**
1. True
2. False

**Correct answer:** Option 1 (True)

**Flag for the question bank:** Hyperscale serverless was preview-only in older documentation. Verify against the portal key.

---

### Question 20/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** An offline database migration keeps live data continuously synchronized so that you can cut over to Azure at any time.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 21/60

- **Instruction:** Select the correct response:
- **Type:** single-select (scenario)

**Question:** Contoso wants to lift and shift an on-premises SQL Server estate to Azure without redesigning its applications. The workload depends on SQL Server Agent, common language runtime (CLR), Database Mail, and distributed transactions, and the team does not want to patch an operating system. Which deployment option should you recommend?

**Options:**
1. Azure SQL Managed Instance
2. SQL Server on Azure Virtual Machines
3. Azure Cosmos DB for NoSQL
4. Azure SQL Database, single database

**Correct answer:** Option 1

---

### Question 22/60 (Repeat of 1/60)

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** How is an Azure landing zone described in the course?

**Options:**
1. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity
2. A migration tool that discovers and assesses on-premises servers before a move to Azure
3. A vault that stores recovery points for Azure and hybrid workloads
4. A billing container that groups subscriptions for chargeback reporting

**Correct answer:** Option 1

---

### Question 23/60 (Repeat of 14/60)

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the compute or integration service to the requirement it satisfies.

**Items:**
1. Virtual machine scale sets
2. Azure Batch
3. Azure Logic Apps
4. Azure Functions

**Choices:**
1. Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
2. Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
3. Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
4. Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule

**Correct answer:**
- Virtual machine scale sets: Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Azure Batch: Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Azure Logic Apps: Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Azure Functions: Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse

---

### Question 24/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** A customer must move 200 TB of archive data into Azure as a one-time bulk transfer from a site with very limited WAN bandwidth. Which data migration path should you recommend?

**Options:**
1. ExpressRoute
2. Public internet transfer
3. Site-to-site VPN
4. Azure Data Box

**Correct answer:** Option 4

---

### Question 25/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** When should you recommend Azure Bastion?

**Options:**
1. When public web applications need protection from OWASP Top 10 vulnerabilities
2. When administrators need to reach virtual machines across multiple peered virtual networks
3. When you want to stop exposing public IP addresses for RDP and SSH on your VMs
4. When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS

**Correct answer:** Options 2, 3 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 26/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 27/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** Azure Cosmos DB for Table and Azure Table Storage share the same table data model and expose the same create, delete, update, and query operations through their SDKs.

**Options:**
1. True
2. False

**Correct answer:** Option 1 (True)

---

### Question 28/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** The Basic tier of Azure Service Bus supports both queues and topics with subscriptions.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 29/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which practices are recommended when designing an Azure Key Vault solution?

**Options:**
1. Turn on soft delete and purge protection
2. Separate key vaults by application, because a vault defines a security boundary
3. Grant every developer the Owner role on the production vault so that deployments never block
4. Restrict access with the vault firewall and virtual network service endpoints, granting least privilege

**Correct answer:** Options 1, 2 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 30/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the data platform service to the role it plays.

**Items:**
1. Azure Data Lake Storage
2. Azure Synapse Analytics
3. Azure Stream Analytics
4. Azure Data Factory

**Choices:**
1. Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
2. Identifies patterns in streamed video and sensor data before the results are visualized
3. Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse
4. Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores

**Correct answer:**
- Azure Data Lake Storage: Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
- Azure Synapse Analytics: Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse
- Azure Stream Analytics: Identifies patterns in streamed video and sensor data before the results are visualized
- Azure Data Factory: Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores

---

### Question 31/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** Immutable blob storage policies are configured at the container level and apply to all objects within that container.

**Options:**
1. True
2. False

**Correct answer:** Option 1 (True)

**Flag for the question bank:** Immutability can also be scoped at the account level or blob-version level. Verify against the portal key.

---

### Question 32/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**
1. Zone-redundant storage (ZRS)
2. Locally redundant storage (LRS)
3. Geo-redundant storage (GRS)
4. Geo-zone-redundant storage (GZRS)

**Choices:**
1. A node within a single datacenter becoming unavailable
2. A region-wide outage in the primary region, by replicating to a secondary region
3. A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
4. An entire datacenter or availability zone in the primary region becoming unavailable

**Correct answer:**
- Zone-redundant storage (ZRS): An entire datacenter or availability zone in the primary region becoming unavailable
- Locally redundant storage (LRS): A node within a single datacenter becoming unavailable
- Geo-redundant storage (GRS): A region-wide outage in the primary region, by replicating to a secondary region
- Geo-zone-redundant storage (GZRS): A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

---

### Question 33/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Traffic Manager routing method to the requirement it meets.

**Items:**
1. Priority
2. Geographic
3. Performance
4. Weighted

**Choices:**
1. Return the endpoint with the lowest measured network latency for the user's IP address range
2. Split traffic across endpoints using weight coefficients
3. Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable
4. Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs

**Correct answer:**
- Priority: Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable
- Geographic: Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs
- Performance: Return the endpoint with the lowest measured network latency for the user's IP address range
- Weighted: Split traffic across endpoints using weight coefficients

---

### Question 34/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Under the Zero Trust guidance, which controls can be required once conditions such as user and role, device compliance, location, and client app have been evaluated?

**Options:**
1. Require multifactor authentication
2. Block legacy authentication
3. Permanently disable multifactor authentication for trusted office locations
4. Force a password reset

**Correct answer:** Options 1, 2 and 4

**Flag for the question bank:** No selection count stated by the portal. Option 2 is technically a block-access policy scoped by the client app condition.

---

### Question 35/60 (Repeat of 13/60)

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Microsoft Entra capability to the requirement it addresses.

**Items:**
1. Microsoft Entra External ID (external tenant)
2. Microsoft Entra B2B
3. Conditional Access
4. Microsoft Entra ID

**Choices:**
1. Provide identity and access management for employees in a cloud or hybrid environment
2. Collaborate securely with guest users and external business partners such as suppliers and vendors
3. Control how customers sign up, sign in, and manage their profiles in your applications
4. Bring signals together into if-then policy decisions that allow access, block access, or require MFA

**Correct answer:**
- Microsoft Entra External ID (external tenant): Control how customers sign up, sign in, and manage their profiles in your applications
- Microsoft Entra B2B: Collaborate securely with guest users and external business partners such as suppliers and vendors
- Conditional Access: Bring signals together into if-then policy decisions that allow access, block access, or require MFA
- Microsoft Entra ID: Provide identity and access management for employees in a cloud or hybrid environment

**Note:** The Conditional Access choice text differs from 13/60 ("allow or block access, or require MFA" there). The mapping is the same.

---

### Question 36/60 (Repeat of 26/60)

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 37/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match each Azure governance construct to its purpose.

**Items:**
1. Subscription
2. Management group
3. Resource tag
4. Resource group

**Choices:**
1. A logical container that is a unit of management and scale, and also a billing boundary
2. A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
3. Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce
4. A container used to manage access, policy, and compliance across multiple subscriptions

**Correct answer:**
- Subscription: A logical container that is a unit of management and scale, and also a billing boundary
- Management group: A container used to manage access, policy, and compliance across multiple subscriptions
- Resource tag: Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce
- Resource group: A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied

---

### Question 38/60 (Repeat of 3/60)

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

**Options:**
1. An application service principal with a client secret held in application configuration
2. A single privileged user account granted the Storage Blob Data Contributor role
3. A system-assigned managed identity on each virtual machine
4. A user-assigned managed identity shared by the virtual machines

**Correct answer:** Option 4

---

### Question 39/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** A regional web application requires Layer 7 load balancing with TLS termination, URL path-based routing to different backend pools, and protection against SQL injection and cross-site scripting. Which service should you recommend?

**Options:**
1. Azure Application Gateway with Web Application Firewall
2. Azure Load Balancer
3. Azure NAT Gateway
4. Azure Traffic Manager

**Correct answer:** Option 1

---

### Question 40/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which statements about soft delete for Azure Files are accurate?

**Options:**
1. It applies to NFS file shares as well as SMB file shares
2. The retention period is configurable between 1 and 365 days
3. It is enabled at the storage account level
4. The retention period is fixed at 30 days

**Correct answer (portal key, verbatim):** "It is enabled at the storage account level", "The retention period is configurable between 1 and 365 days". In on-screen order these are Options 2 and 3.

**Source:** Portal answer key.

**Difference from my answer:** I answered Options 1, 2 and 3. The portal scored this 0.5 out of 1. Option 1 (NFS) is not part of the correct answer per the portal.

**Flag for the question bank:** NFS soft delete. Course and current Microsoft documentation may disagree.

---

### Question 41/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the data classification to the Azure storage service used for it.

**Items:**
1. Azure SQL Database
2. Azure Blob Storage
3. Azure Files
4. Azure Cosmos DB

**Choices:**
1. SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
2. Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema
3. Structured relational data with a fixed shared schema of tables, rows, columns, and keys
4. Semi-structured data such as JSON documents whose fields differ from one record to the next

**Correct answer:**
- Azure SQL Database: Structured relational data with a fixed shared schema of tables, rows, columns, and keys
- Azure Blob Storage: Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema
- Azure Files: SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
- Azure Cosmos DB: Semi-structured data such as JSON documents whose fields differ from one record to the next

---

### Question 42/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which advantages does Azure Virtual WAN add over a self-managed hub-spoke topology?

**Options:**
1. Branch-to-Azure and branch-to-branch connectivity
2. Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
3. Removal of any need for on-premises VPN devices or ExpressRoute circuits
4. Full-meshed hubs among Azure virtual networks

**Correct answer:** Options 1, 2 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 43/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which workloads can be protected by Azure Backup as presented in the course?

**Options:**
1. On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent
2. Azure Files shares and Azure Managed Disks
3. Continuous, near real-time replication of an Azure VM to a secondary region for regional failover
4. SQL Server and SAP HANA databases running in Azure virtual machines

**Correct answer:** Options 1, 2 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 44/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** System routes that Azure creates in a subnet route table can be edited directly after they are created.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 45/60 (Repeat of 10/60)

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure Migrate tool to its usage.

**Items:**
1. Web App Assessment
2. Data Box
3. Database Assessment
4. Server Assessment

**Choices:**
1. Assesses on-premises web apps and migrates them to Azure
2. Moves large amounts of offline data to Azure
3. Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
4. Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure

**Correct answer:**
- Web App Assessment: Assesses on-premises web apps and migrates them to Azure
- Data Box: Moves large amounts of offline data to Azure
- Database Assessment: Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Server Assessment: Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure

---

### Question 46/60 (Repeat of 2/60)

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the cloud migration strategy to the business driver that leads to it.

**Items:**
1. Retire
2. Rehost
3. Replatform
4. Rearchitect

**Choices:**
1. The workload is redundant or low value and should be decommissioned
2. Minimal business disruption is required and no modernization is planned in the near future
3. Architecture changes are needed to unlock cloud-native capabilities
4. PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability

**Correct answer:**
- Retire: The workload is redundant or low value and should be decommissioned
- Rehost: Minimal business disruption is required and no modernization is planned in the near future
- Replatform: PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Rearchitect: Architecture changes are needed to unlock cloud-native capabilities

---

### Question 47/60 (Repeat of 32/60)

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**
1. Locally redundant storage (LRS)
2. Geo-zone-redundant storage (GZRS)
3. Zone-redundant storage (ZRS)
4. Geo-redundant storage (GRS)

**Choices:**
1. A region-wide outage in the primary region, by replicating to a secondary region
2. An entire datacenter or availability zone in the primary region becoming unavailable
3. A node within a single datacenter becoming unavailable
4. A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

**Correct answer:**
- Locally redundant storage (LRS): A node within a single datacenter becoming unavailable
- Geo-zone-redundant storage (GZRS): A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- Zone-redundant storage (ZRS): An entire datacenter or availability zone in the primary region becoming unavailable
- Geo-redundant storage (GRS): A region-wide outage in the primary region, by replicating to a secondary region

---

### Question 48/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which statements about Azure Bastion are accurate?

**Options:**
1. It removes the need to expose RDP and SSH public IP addresses on your virtual machines
2. It removes the need for network security groups anywhere in the virtual network
3. It inspects HTTP traffic and blocks OWASP Top 10 attacks
4. It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS

**Correct answer:** Options 1 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 49/60

- **Instruction:** Select the correct response:
- **Type:** single-select (scenario)

**Question:** A large enterprise application has its database, web front end, and networking managed by three different teams, each with its own security, compliance, and deployment lifecycle. Which resource group design should you recommend?

**Options:**
1. No resource groups at all, applying role assignments directly to each resource
2. Separate resource groups per component, so access control, governance, and deployment stay independent
3. A single resource group holding every resource, for simpler monitoring and clean-up
4. One resource group per Azure region, regardless of which team owns the component

**Correct answer:** Option 2

---

### Question 50/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which statements about just-in-time (JIT) network access are accurate?

**Options:**
1. It works only with ports 3389 and 22
2. It permanently opens RDP and SSH to the corporate IP range
3. Management ports stay blocked until access is requested and approved
4. It integrates with network security groups and Azure Firewall

**Correct answer:** Options 3 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 51/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which endpoint types can be added to an Azure Traffic Manager profile?

**Options:**
1. Nested endpoints that reference a child Traffic Manager profile
2. External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure
3. Private endpoints exposed through Azure Private Link
4. Azure endpoints for services hosted in Azure, such as web apps and public IP address resources

**Correct answer:** Options 1, 2 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 52/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the messaging or eventing service to the scenario it best fits.

**Items:**
1. Azure Service Bus queue
2. Azure Event Grid
3. Azure Event Hubs
4. Azure Service Bus topic

**Choices:**
1. Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
2. Millions of camera and sensor events per second are streamed for real-time analysis and later storage
3. Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message
4. A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue

**Correct answer:**
- Azure Service Bus queue: Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
- Azure Event Grid: A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
- Azure Event Hubs: Millions of camera and sensor events per second are streamed for real-time analysis and later storage
- Azure Service Bus topic: Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message

---

### Question 53/60

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the monitoring or identity-governance capability to its description.

**Items:**
1. Log Analytics workspace
2. Azure Monitor
3. Microsoft Entra ID Protection
4. Access reviews

**Choices:**
1. Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights
2. Recurring review of group memberships, application access, and role assignments so that only the right people keep access
3. Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
4. A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data

**Correct answer:**
- Log Analytics workspace: A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
- Azure Monitor: Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights
- Microsoft Entra ID Protection: Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
- Access reviews: Recurring review of group memberships, application access, and role assignments so that only the right people keep access

---

### Question 54/60 (Repeat of 9/60)

- **Instruction:** Match each item to a choice:
- **Type:** matching

**Question:** Match the Azure network security service to its purpose.

**Items:**
1. Network security group
2. Web Application Firewall
3. Azure Private Link
4. Azure Firewall

**Choices:**
1. Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
2. A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
3. Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
4. A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols

**Correct answer:**
- Network security group: A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Web Application Firewall: Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Azure Private Link: Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- Azure Firewall: A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols

---

### Question 55/60

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** An Azure NAT gateway permits unsolicited inbound connections from the internet, provided a network security group rule allows them.

**Options:**
1. True
2. False

**Correct answer:** Option 2 (False)

---

### Question 56/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** What does a Log Analytics workspace provide?

**Options:**
1. Automatic replication of collected log data to every Azure region
2. A scope for configuring settings such as pricing tier, retention, and data capping
3. A geographic location for the storage of collected log data
4. Data isolation, so that different users can be granted different access rights

**Correct answer:** Options 2, 3 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 57/60 (Repeat of 56/60)

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** What does a Log Analytics workspace provide?

**Options:**
1. Automatic replication of collected log data to every Azure region
2. Data isolation, so that different users can be granted different access rights
3. A geographic location for the storage of collected log data
4. A scope for configuring settings such as pricing tier, retention, and data capping

**Correct answer:** Options 2, 3 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 58/60

- **Instruction:** Select the correct response:
- **Type:** single-select

**Question:** A customer is designing their Azure management group hierarchy for the first time. Which approach matches the design guidance given in the governance module?

**Options:**
1. Mirror the full organizational chart, creating a nested management group for every team
2. Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group
3. Create one management group per resource so that policy can be targeted precisely
4. Skip management groups and apply all policy and role assignments directly to each resource group

**Correct answer:** Option 2

---

### Question 59/60

- **Instruction:** Select the correct response(s):
- **Type:** multi-select (portal states no count)

**Question:** Which situations are presented as good fits for Azure Container Instances (ACI)?

**Options:**
1. A large microservices platform that needs automatic cluster node and pod scaling
2. Rapidly provisioned development, test, or proof-of-concept environments
3. Burst capacity that overflows from Azure Kubernetes Service
4. Short-lived processes such as scheduled batch or ETL jobs

**Correct answer:** Options 2, 3 and 4

**Flag for the question bank:** No selection count stated by the portal.

---

### Question 60/60 (Repeat of 19/60)

- **Instruction:** Select the correct response:
- **Type:** true/false

**Statement:** The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

**Options:**
1. True
2. False

**Correct answer:** Option 1 (True)

**Flag for the question bank:** Hyperscale serverless was preview-only in older documentation. Verify against the portal key.
