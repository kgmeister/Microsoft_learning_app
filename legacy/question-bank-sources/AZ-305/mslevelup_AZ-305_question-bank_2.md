# MS Level Up AZ-305 Question Bank 2

Source: MS Level Up AZ-305 practice set (60 questions), transcribed from on-screen screenshots in on-screen option order.

Notes for use:
- The platform showed no answer key. All correct answers below are my own, not the platform's.
- Matching questions list the left-hand items in on-screen order, then the choices in on-screen order, then the correct pairs.
- No case studies appeared in this set. Every question is standalone.
- Items to verify against an official source before relying on them: 16 (NFS soft delete), 21 and 54 (StandardV2 NAT gateway capabilities), 43 (Service Bus size limits), 51 (container versus version-level immutability).
- Repeats within this set (same content, options sometimes reordered): 1 = 10, 3 = 52, 6 = 17, 19 = 47, 25 = 60, 26 = 34, 27 = 28, 29 = 32, 37 = 41, 39 = 56, 42 = 46, 44 = 49, 9 = 48.

---

## 1/60

**Type:** Select the correct response

The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

- [x] True
- [ ] False

**Correct answer:** True

---

## 2/60

**Type:** Select the correct response

System routes that Azure creates in a subnet route table can be edited directly after they are created.

- [ ] True
- [x] False

**Correct answer:** False

---

## 3/60

**Type:** Select the correct response

Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

- [ ] True
- [x] False

**Correct answer:** False

---

## 4/60

**Type:** Match each item to a choice

Match the hybrid connectivity option to the scenario it fits.

**Items:**
1. Point-to-site VPN
2. Site-to-site VPN
3. ExpressRoute with VPN failover
4. ExpressRoute

**Choices:**
- A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet
- An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
- A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
- A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails

**Correct matches:**
- Point-to-site VPN → A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
- Site-to-site VPN → An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
- ExpressRoute with VPN failover → A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails
- ExpressRoute → A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet

---

## 5/60

**Type:** Select the correct response

Azure Cosmos DB for Table and Azure Table Storage share the same table data model and expose the same create, delete, update, and query operations through their SDKs.

- [x] True
- [ ] False

**Correct answer:** True

---

## 6/60

**Type:** Match each item to a choice

Match the Azure Migrate tool to its usage.

**Items:**
1. Data Box
2. Server Assessment
3. Database Assessment
4. Web App Assessment

**Choices:**
- Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Moves large amounts of offline data to Azure
- Assesses on-premises web apps and migrates them to Azure
- Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure

**Correct matches:**
- Data Box → Moves large amounts of offline data to Azure
- Server Assessment → Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Database Assessment → Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Web App Assessment → Assesses on-premises web apps and migrates them to Azure

---

## 7/60

**Type:** Select the correct response

An offline database migration keeps live data continuously synchronized so that you can cut over to Azure at any time.

- [ ] True
- [x] False

**Correct answer:** False

---

## 8/60

**Type:** Match each item to a choice

Match the Traffic Manager routing method to the requirement it meets.

**Items:**
1. Performance
2. Geographic
3. Priority
4. Weighted

**Choices:**
- Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable
- Return the endpoint with the lowest measured network latency for the user's IP address range
- Split traffic across endpoints using weight coefficients
- Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs

**Correct matches:**
- Performance → Return the endpoint with the lowest measured network latency for the user's IP address range
- Geographic → Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs
- Priority → Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable
- Weighted → Split traffic across endpoints using weight coefficients

---

## 9/60

**Type:** Select the correct response(s)

What does a Log Analytics workspace provide?

- [ ] Automatic replication of collected log data to every Azure region
- [x] Data isolation, so that different users can be granted different access rights
- [x] A geographic location for the storage of collected log data
- [x] A scope for configuring settings such as pricing tier, retention, and data capping

**Correct answers:** Data isolation, so that different users can be granted different access rights; A geographic location for the storage of collected log data; A scope for configuring settings such as pricing tier, retention, and data capping

---

## 10/60

**Type:** Select the correct response

The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

- [x] True
- [ ] False

**Correct answer:** True

---

## 11/60

**Type:** Match each item to a choice

Match the data classification to the Azure storage service used for it.

**Items:**
1. Azure Files
2. Azure Cosmos DB
3. Azure Blob Storage
4. Azure SQL Database

**Choices:**
- Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema
- SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
- Semi-structured data such as JSON documents whose fields differ from one record to the next
- Structured relational data with a fixed shared schema of tables, rows, columns, and keys

**Correct matches:**
- Azure Files → SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
- Azure Cosmos DB → Semi-structured data such as JSON documents whose fields differ from one record to the next
- Azure Blob Storage → Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema
- Azure SQL Database → Structured relational data with a fixed shared schema of tables, rows, columns, and keys

---

## 12/60

**Type:** Select the correct response

Contoso wants to lift and shift an on-premises SQL Server estate to Azure without redesigning its applications. The workload depends on SQL Server Agent, common language runtime (CLR), Database Mail, and distributed transactions, and the team does not want to patch an operating system. Which deployment option should you recommend?

- [ ] Azure SQL Database, single database
- [ ] Azure Cosmos DB for NoSQL
- [ ] SQL Server on Azure Virtual Machines
- [x] Azure SQL Managed Instance

**Correct answer:** Azure SQL Managed Instance

---

## 13/60

**Type:** Select the correct response(s)

Which statements about just-in-time (JIT) network access are accurate?

- [ ] It permanently opens RDP and SSH to the corporate IP range
- [x] It integrates with network security groups and Azure Firewall
- [ ] It works only with ports 3389 and 22
- [x] Management ports stay blocked until access is requested and approved

**Correct answers:** It integrates with network security groups and Azure Firewall; Management ports stay blocked until access is requested and approved

---

## 14/60

**Type:** Select the correct response(s)

When should you recommend Azure Bastion?

- [x] When you want to stop exposing public IP addresses for RDP and SSH on your VMs
- [ ] When public web applications need protection from OWASP Top 10 vulnerabilities
- [x] When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS
- [x] When administrators need to reach virtual machines across multiple peered virtual networks

**Correct answers:** When you want to stop exposing public IP addresses for RDP and SSH on your VMs; When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS; When administrators need to reach virtual machines across multiple peered virtual networks

---

## 15/60

**Type:** Match each item to a choice

Match each Azure governance construct to its purpose.

**Items:**
1. Resource group
2. Resource tag
3. Subscription
4. Management group

**Choices:**
- A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
- A logical container that is a unit of management and scale, and also a billing boundary
- A container used to manage access, policy, and compliance across multiple subscriptions
- Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce

**Correct matches:**
- Resource group → A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
- Resource tag → Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce
- Subscription → A logical container that is a unit of management and scale, and also a billing boundary
- Management group → A container used to manage access, policy, and compliance across multiple subscriptions

---

## 16/60

**Type:** Select the correct response(s)

Which statements about soft delete for Azure Files are accurate?

- [x] It is enabled at the storage account level
- [x] The retention period is configurable between 1 and 365 days
- [ ] The retention period is fixed at 30 days
- [ ] It applies to NFS file shares as well as SMB file shares

**Correct answers:** It is enabled at the storage account level; The retention period is configurable between 1 and 365 days

**Verify:** Current Microsoft documentation supports soft delete for NFS only on premium (FileStorage) LRS/ZRS shares, not on standard shares. A Microsoft Learn training module states that soft delete doesn't work for NFS shares. The last option is treated as false, with this caveat.

---

## 17/60

**Type:** Match each item to a choice

Match the Azure Migrate tool to its usage.

**Items:**
1. Data Box
2. Server Assessment
3. Database Assessment
4. Web App Assessment

**Choices:**
- Assesses on-premises web apps and migrates them to Azure
- Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Moves large amounts of offline data to Azure

**Correct matches:**
- Data Box → Moves large amounts of offline data to Azure
- Server Assessment → Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Database Assessment → Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Web App Assessment → Assesses on-premises web apps and migrates them to Azure

---

## 18/60

**Type:** Select the correct response

The Basic tier of Azure Service Bus supports both queues and topics with subscriptions.

- [ ] True
- [x] False

**Correct answer:** False

---

## 19/60

**Type:** Match each item to a choice

Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**
1. Geo-redundant storage (GRS)
2. Zone-redundant storage (ZRS)
3. Locally redundant storage (LRS)
4. Geo-zone-redundant storage (GZRS)

**Choices:**
- A node within a single datacenter becoming unavailable
- A region-wide outage in the primary region, by replicating to a secondary region
- A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- An entire datacenter or availability zone in the primary region becoming unavailable

**Correct matches:**
- Geo-redundant storage (GRS) → A region-wide outage in the primary region, by replicating to a secondary region
- Zone-redundant storage (ZRS) → An entire datacenter or availability zone in the primary region becoming unavailable
- Locally redundant storage (LRS) → A node within a single datacenter becoming unavailable
- Geo-zone-redundant storage (GZRS) → A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

---

## 20/60

**Type:** Select the correct response(s)

Under the Zero Trust guidance, which controls can be required once conditions such as user and role, device compliance, location, and client app have been evaluated?

- [x] Force a password reset
- [x] Require multifactor authentication
- [ ] Permanently disable multifactor authentication for trusted office locations
- [x] Block legacy authentication

**Correct answers:** Force a password reset; Require multifactor authentication; Block legacy authentication

---

## 21/60

**Type:** Select the correct response(s)

Which capabilities does the StandardV2 NAT gateway SKU add over the Standard SKU?

- [x] Zone redundancy across all availability zones in a region
- [x] Flow log support for outbound traffic analysis
- [ ] Support for unsolicited inbound connections from the internet
- [ ] Removal of the requirement for any public IP address

**Correct answers:** Zone redundancy across all availability zones in a region; Flow log support for outbound traffic analysis

**Verify:** StandardV2 is a newer SKU. Check the capability list against the live NAT gateway documentation.

---

## 22/60

**Type:** Select the correct response(s)

Which endpoint types can be added to an Azure Traffic Manager profile?

- [ ] Private endpoints exposed through Azure Private Link
- [x] Nested endpoints that reference a child Traffic Manager profile
- [x] External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure
- [x] Azure endpoints for services hosted in Azure, such as web apps and public IP address resources

**Correct answers:** Nested endpoints that reference a child Traffic Manager profile; External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure; Azure endpoints for services hosted in Azure, such as web apps and public IP address resources

---

## 23/60

**Type:** Select the correct response

An Azure NAT gateway permits unsolicited inbound connections from the internet, provided a network security group rule allows them.

- [ ] True
- [x] False

**Correct answer:** False

---

## 24/60

**Type:** Select the correct response

A customer must move 200 TB of archive data into Azure as a one-time bulk transfer from a site with very limited WAN bandwidth. Which data migration path should you recommend?

- [ ] ExpressRoute
- [ ] Site-to-site VPN
- [ ] Public internet transfer
- [x] Azure Data Box

**Correct answer:** Azure Data Box

---

## 25/60

**Type:** Match each item to a choice

Match the compute or integration service to the requirement it satisfies.

**Items:**
1. Azure Batch
2. Virtual machine scale sets
3. Azure Logic Apps
4. Azure Functions

**Choices:**
- Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes

**Correct matches:**
- Azure Batch → Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Virtual machine scale sets → Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Azure Logic Apps → Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Azure Functions → Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse

---

## 26/60

**Type:** Match each item to a choice

Match the Microsoft Entra capability to the requirement it addresses.

**Items:**
1. Microsoft Entra ID
2. Conditional Access
3. Microsoft Entra External ID (external tenant)
4. Microsoft Entra B2B

**Choices:**
- Bring signals together into if-then policy decisions that allow access, block access, or require MFA
- Provide identity and access management for employees in a cloud or hybrid environment
- Control how customers sign up, sign in, and manage their profiles in your applications
- Collaborate securely with guest users and external business partners such as suppliers and vendors

**Correct matches:**
- Microsoft Entra ID → Provide identity and access management for employees in a cloud or hybrid environment
- Conditional Access → Bring signals together into if-then policy decisions that allow access, block access, or require MFA
- Microsoft Entra External ID (external tenant) → Control how customers sign up, sign in, and manage their profiles in your applications
- Microsoft Entra B2B → Collaborate securely with guest users and external business partners such as suppliers and vendors

---

## 27/60

**Type:** Match each item to a choice

Match the cloud migration strategy to the business driver that leads to it.

**Items:**
1. Rearchitect
2. Rehost
3. Replatform
4. Retire

**Choices:**
- PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- The workload is redundant or low value and should be decommissioned
- Architecture changes are needed to unlock cloud-native capabilities
- Minimal business disruption is required and no modernization is planned in the near future

**Correct matches:**
- Rearchitect → Architecture changes are needed to unlock cloud-native capabilities
- Rehost → Minimal business disruption is required and no modernization is planned in the near future
- Replatform → PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Retire → The workload is redundant or low value and should be decommissioned

---

## 28/60

**Type:** Match each item to a choice

Match the cloud migration strategy to the business driver that leads to it.

**Items:**
1. Rehost
2. Retire
3. Replatform
4. Rearchitect

**Choices:**
- Minimal business disruption is required and no modernization is planned in the near future
- PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- The workload is redundant or low value and should be decommissioned
- Architecture changes are needed to unlock cloud-native capabilities

**Correct matches:**
- Rehost → Minimal business disruption is required and no modernization is planned in the near future
- Retire → The workload is redundant or low value and should be decommissioned
- Replatform → PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Rearchitect → Architecture changes are needed to unlock cloud-native capabilities

---

## 29/60

**Type:** Select the correct response

ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

- [ ] True
- [x] False

**Correct answer:** False

---

## 30/60

**Type:** Select the correct response(s)

Which situations are presented as good fits for Azure Container Instances (ACI)?

- [x] Burst capacity that overflows from Azure Kubernetes Service
- [x] Rapidly provisioned development, test, or proof-of-concept environments
- [x] Short-lived processes such as scheduled batch or ETL jobs
- [ ] A large microservices platform that needs automatic cluster node and pod scaling

**Correct answers:** Burst capacity that overflows from Azure Kubernetes Service; Rapidly provisioned development, test, or proof-of-concept environments; Short-lived processes such as scheduled batch or ETL jobs

---

## 31/60

**Type:** Select the correct response

A customer is designing their Azure management group hierarchy for the first time. Which approach matches the design guidance given in the governance module?

- [ ] Skip management groups and apply all policy and role assignments directly to each resource group
- [ ] Mirror the full organizational chart, creating a nested management group for every team
- [x] Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group
- [ ] Create one management group per resource so that policy can be targeted precisely

**Correct answer:** Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group

---

## 32/60

**Type:** Select the correct response

ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

- [ ] True
- [x] False

**Correct answer:** False

---

## 33/60

**Type:** Match each item to a choice

Match the messaging or eventing service to the scenario it best fits.

**Items:**
1. Azure Event Grid
2. Azure Service Bus topic
3. Azure Service Bus queue
4. Azure Event Hubs

**Choices:**
- Millions of camera and sensor events per second are streamed for real-time analysis and later storage
- Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message
- Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
- A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue

**Correct matches:**
- Azure Event Grid → A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
- Azure Service Bus topic → Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message
- Azure Service Bus queue → Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
- Azure Event Hubs → Millions of camera and sensor events per second are streamed for real-time analysis and later storage

---

## 34/60

**Type:** Match each item to a choice

Match the Microsoft Entra capability to the requirement it addresses.

**Items:**
1. Conditional Access
2. Microsoft Entra External ID (external tenant)
3. Microsoft Entra B2B
4. Microsoft Entra ID

**Choices:**
- Control how customers sign up, sign in, and manage their profiles in your applications
- Bring signals together into if-then policy decisions that allow or block access, or require MFA
- Provide identity and access management for employees in a cloud or hybrid environment
- Collaborate securely with guest users and external business partners such as suppliers and vendors

**Correct matches:**
- Conditional Access → Bring signals together into if-then policy decisions that allow or block access, or require MFA
- Microsoft Entra External ID (external tenant) → Control how customers sign up, sign in, and manage their profiles in your applications
- Microsoft Entra B2B → Collaborate securely with guest users and external business partners such as suppliers and vendors
- Microsoft Entra ID → Provide identity and access management for employees in a cloud or hybrid environment

---

## 35/60

**Type:** Match each item to a choice

Match the data platform service to the role it plays.

**Items:**
1. Azure Stream Analytics
2. Azure Data Factory
3. Azure Data Lake Storage
4. Azure Synapse Analytics

**Choices:**
- Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores
- Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
- Identifies patterns in streamed video and sensor data before the results are visualized
- Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse

**Correct matches:**
- Azure Stream Analytics → Identifies patterns in streamed video and sensor data before the results are visualized
- Azure Data Factory → Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores
- Azure Data Lake Storage → Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
- Azure Synapse Analytics → Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse

---

## 36/60

**Type:** Select the correct response

A regional web application requires Layer 7 load balancing with TLS termination, URL path-based routing to different backend pools, and protection against SQL injection and cross-site scripting. Which service should you recommend?

- [ ] Azure Load Balancer
- [ ] Azure Traffic Manager
- [x] Azure Application Gateway with Web Application Firewall
- [ ] Azure NAT Gateway

**Correct answer:** Azure Application Gateway with Web Application Firewall

---

## 37/60

**Type:** Select the correct response

Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

- [ ] A single privileged user account granted the Storage Blob Data Contributor role
- [ ] A system-assigned managed identity on each virtual machine
- [x] A user-assigned managed identity shared by the virtual machines
- [ ] An application service principal with a client secret held in application configuration

**Correct answer:** A user-assigned managed identity shared by the virtual machines

---

## 38/60

**Type:** Select the correct response(s)

Which statements about Azure Bastion are accurate?

- [ ] It inspects HTTP traffic and blocks OWASP Top 10 attacks
- [x] It removes the need to expose RDP and SSH public IP addresses on your virtual machines
- [ ] It removes the need for network security groups anywhere in the virtual network
- [x] It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS

**Correct answers:** It removes the need to expose RDP and SSH public IP addresses on your virtual machines; It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS

---

## 39/60

**Type:** Select the correct response

In the vCore-based purchasing model, which Azure SQL Database service tier is described as designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

- [ ] Basic
- [ ] General Purpose
- [x] Business Critical
- [ ] Standard

**Correct answer:** Business Critical

---

## 40/60

**Type:** Select the correct response

A large enterprise application has its database, web front end, and networking managed by three different teams, each with its own security, compliance, and deployment lifecycle. Which resource group design should you recommend?

- [x] Separate resource groups per component, so access control, governance, and deployment stay independent
- [ ] No resource groups at all, applying role assignments directly to each resource
- [ ] A single resource group holding every resource, for simpler monitoring and clean-up
- [ ] One resource group per Azure region, regardless of which team owns the component

**Correct answer:** Separate resource groups per component, so access control, governance, and deployment stay independent

---

## 41/60

**Type:** Select the correct response

Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

- [ ] A single privileged user account granted the Storage Blob Data Contributor role
- [ ] An application service principal with a client secret held in application configuration
- [ ] A system-assigned managed identity on each virtual machine
- [x] A user-assigned managed identity shared by the virtual machines

**Correct answer:** A user-assigned managed identity shared by the virtual machines

---

## 42/60

**Type:** Match each item to a choice

Match the Azure network security service to its purpose.

**Items:**
1. Web Application Firewall
2. Network security group
3. Azure Firewall
4. Azure Private Link

**Choices:**
- Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure

**Correct matches:**
- Web Application Firewall → Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Network security group → A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Azure Firewall → A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Azure Private Link → Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure

---

## 43/60

**Type:** Select the correct response

An application must hold more than 80 GB of queued messages, must track processing progress for an individual message so that a second worker can resume if the first one crashes, and requires server-side logs of all transactions executed against the queue. Which service should you recommend?

- [ ] Azure Service Bus queue on the Premium tier
- [ ] Azure Event Grid custom topic
- [x] Azure Queue Storage
- [ ] Azure Event Hubs

**Correct answer:** Azure Queue Storage

**Verify:** Service Bus entity size limits have changed over time. Check the current limits for the Premium tier.

---

## 44/60

**Type:** Select the correct response

How is an Azure landing zone described in the course?

- [ ] A vault that stores recovery points for Azure and hybrid workloads
- [x] An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity
- [ ] A migration tool that discovers and assesses on-premises servers before a move to Azure
- [ ] A billing container that groups subscriptions for chargeback reporting

**Correct answer:** An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

---

## 45/60

**Type:** Select the correct response(s)

Which practices are recommended when designing an Azure Key Vault solution?

- [x] Turn on soft delete and purge protection
- [x] Separate key vaults by application, because a vault defines a security boundary
- [ ] Grant every developer the Owner role on the production vault so that deployments never block
- [x] Restrict access with the vault firewall and virtual network service endpoints, granting least privilege

**Correct answers:** Turn on soft delete and purge protection; Separate key vaults by application, because a vault defines a security boundary; Restrict access with the vault firewall and virtual network service endpoints, granting least privilege

---

## 46/60

**Type:** Match each item to a choice

Match the Azure network security service to its purpose.

**Items:**
1. Web Application Firewall
2. Azure Firewall
3. Network security group
4. Azure Private Link

**Choices:**
- A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10

**Correct matches:**
- Web Application Firewall → Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Azure Firewall → A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Network security group → A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Azure Private Link → Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure

---

## 47/60

**Type:** Match each item to a choice

Match the Azure Storage redundancy option to the failure it is designed to withstand.

**Items:**
1. Geo-redundant storage (GRS)
2. Zone-redundant storage (ZRS)
3. Locally redundant storage (LRS)
4. Geo-zone-redundant storage (GZRS)

**Choices:**
- A region-wide outage in the primary region, by replicating to a secondary region
- A node within a single datacenter becoming unavailable
- A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- An entire datacenter or availability zone in the primary region becoming unavailable

**Correct matches:**
- Geo-redundant storage (GRS) → A region-wide outage in the primary region, by replicating to a secondary region
- Zone-redundant storage (ZRS) → An entire datacenter or availability zone in the primary region becoming unavailable
- Locally redundant storage (LRS) → A node within a single datacenter becoming unavailable
- Geo-zone-redundant storage (GZRS) → A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

---

## 48/60

**Type:** Select the correct response(s)

What does a Log Analytics workspace provide?

- [ ] Automatic replication of collected log data to every Azure region
- [x] A scope for configuring settings such as pricing tier, retention, and data capping
- [x] A geographic location for the storage of collected log data
- [x] Data isolation, so that different users can be granted different access rights

**Correct answers:** A scope for configuring settings such as pricing tier, retention, and data capping; A geographic location for the storage of collected log data; Data isolation, so that different users can be granted different access rights

---

## 49/60

**Type:** Select the correct response

How is an Azure landing zone described in the course?

- [ ] A migration tool that discovers and assesses on-premises servers before a move to Azure
- [ ] A vault that stores recovery points for Azure and hybrid workloads
- [x] An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity
- [ ] A billing container that groups subscriptions for chargeback reporting

**Correct answer:** An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

---

## 50/60

**Type:** Select the correct response(s)

Which workloads can be protected by Azure Backup as presented in the course?

- [x] SQL Server and SAP HANA databases running in Azure virtual machines
- [x] On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent
- [ ] Continuous, near real-time replication of an Azure VM to a secondary region for regional failover
- [x] Azure Files shares and Azure Managed Disks

**Correct answers:** SQL Server and SAP HANA databases running in Azure virtual machines; On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent; Azure Files shares and Azure Managed Disks

---

## 51/60

**Type:** Select the correct response

Immutable blob storage policies are configured at the container level and apply to all objects within that container.

- [x] True
- [ ] False

**Correct answer:** True

**Verify:** Azure also supports version-level immutability, where a policy applies to individual blob versions. The statement is true for container-level policies, and the course wording suggests True is intended. Check against the live documentation.

---

## 52/60

**Type:** Select the correct response

Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

- [ ] True
- [x] False

**Correct answer:** False

---

## 53/60

**Type:** Select the correct response

Always On Failover Cluster Instance protects at the instance level, while Always On availability groups and log shipping protect at the database level.

- [x] True
- [ ] False

**Correct answer:** True

---

## 54/60

**Type:** Select the correct response

A production workload needs outbound-only internet connectivity that remains available if a single availability zone fails, supports IPv6 addressing, and produces flow logs for traffic analysis. Which option should you recommend?

- [ ] An instance-level public IP address on each virtual machine
- [ ] A Standard NAT gateway
- [x] A StandardV2 NAT gateway
- [ ] A public load balancer with outbound rules

**Correct answer:** A StandardV2 NAT gateway

**Verify:** StandardV2 is a newer SKU. Check the capability list against the live NAT gateway documentation.

---

## 55/60

**Type:** Select the correct response(s)

Which advantages does Azure Virtual WAN add over a self-managed hub-spoke topology?

- [x] Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
- [x] Branch-to-Azure and branch-to-branch connectivity
- [ ] Removal of any need for on-premises VPN devices or ExpressRoute circuits
- [x] Full-meshed hubs among Azure virtual networks

**Correct answers:** Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site; Branch-to-Azure and branch-to-branch connectivity; Full-meshed hubs among Azure virtual networks

---

## 56/60

**Type:** Select the correct response

In the vCore-based purchasing model, which Azure SQL Database service tier is designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

- [ ] Standard
- [ ] General Purpose
- [ ] Basic
- [x] Business Critical

**Correct answer:** Business Critical

---

## 57/60

**Type:** Match each item to a choice

Match the Azure Files storage tier to the workload it suits.

**Items:**
1. Premium
2. Cool
3. Transaction optimized
4. Hot

**Choices:**
- Cost-efficient HDD-backed storage optimized for online archive scenarios
- HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
- SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting
- HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications

**Correct matches:**
- Premium → SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting
- Cool → Cost-efficient HDD-backed storage optimized for online archive scenarios
- Transaction optimized → HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications
- Hot → HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync

---

## 58/60

**Type:** Match each item to a choice

Match the monitoring or identity-governance capability to its description.

**Items:**
1. Log Analytics workspace
2. Microsoft Entra ID Protection
3. Access reviews
4. Azure Monitor

**Choices:**
- Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights
- Recurring review of group memberships, application access, and role assignments so that only the right people keep access
- Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
- A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data

**Correct matches:**
- Log Analytics workspace → A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
- Microsoft Entra ID Protection → Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
- Access reviews → Recurring review of group memberships, application access, and role assignments so that only the right people keep access
- Azure Monitor → Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights

---

## 59/60

**Type:** Match each item to a choice

Match the Azure virtual machine family to the workload it is optimized for.

**Items:**
1. E family
2. B family
3. N family
4. L family

**Choices:**
- Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers
- Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
- GPU-accelerated work such as AI model training, inference, and immersive visualization
- Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis

**Correct matches:**
- E family → Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
- B family → Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers
- N family → GPU-accelerated work such as AI model training, inference, and immersive visualization
- L family → Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis

---

## 60/60

**Type:** Match each item to a choice

Match the compute or integration service to the requirement it satisfies.

**Items:**
1. Azure Functions
2. Azure Batch
3. Virtual machine scale sets
4. Azure Logic Apps

**Choices:**
- Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule

**Correct matches:**
- Azure Functions → Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Azure Batch → Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Virtual machine scale sets → Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Azure Logic Apps → Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
