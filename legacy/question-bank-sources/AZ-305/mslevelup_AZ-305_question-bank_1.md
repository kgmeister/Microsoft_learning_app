# mslevelup AZ-305 Question Bank 1

Source: MS Level Up AZ-305 practice set, 60 questions, 1 point each, transcribed from screenshots.

## Notes for use

- Question text, option text, and instruction lines are transcribed verbatim from the screenshots. Option order is the on-screen order. The platform shows no option letters, so the numbers or letters below are positional indexes added for reference only.
- Matching questions list the left-hand items first, then the choices in their on-screen order, then the correct pairs.
- The platform did not display an answer key. The correct answers below were worked out during the study session. Questions worth verifying against an official source: 4 (NFS soft delete), 22 (which controls count), 25 (container-level versus version-level scope).
- Case studies: none were present. All 60 questions are standalone. Question 53 names Contoso, but its scenario text appears only in that question and is not shared with any other question, so there is no separate case study section.
- Repeated questions (same text, sometimes with options or items in a different order): 2 and 40; 3 and 48; 6 and 34; 12 and 30; 13 and 18; 15 and 16; 24 and 29; 27 and 32; 35 and 50 (the Conditional Access choice is worded slightly differently); 37 and 51; 41 and 56; 43 and 60; 57 and 58.

---

## Question 1/60

1 Point

Match the Azure Files storage tier to the workload it suits.

Match each item to a choice:

Items:
- Premium
- Cool
- Hot
- Transaction optimized

Choices:
- HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
- SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting
- HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications
- Cost-efficient HDD-backed storage optimized for online archive scenarios

Correct answer:
- Premium: SSD-backed shares with consistent high performance and low latency for the most I/O-intensive workloads, such as databases and web site hosting
- Cool: Cost-efficient HDD-backed storage optimized for online archive scenarios
- Hot: HDD-backed storage optimized for general purpose file sharing such as team shares and Azure File Sync
- Transaction optimized: HDD-backed shares for transaction-heavy workloads that do not need premium latency, such as back-end storage for applications

---

## Question 2/60

1 Point

Match the cloud migration strategy to the business driver that leads to it.

Match each item to a choice:

Items:
- Rearchitect
- Rehost
- Retire
- Replatform

Choices:
- Architecture changes are needed to unlock cloud-native capabilities
- PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- The workload is redundant or low value and should be decommissioned
- Minimal business disruption is required and no modernization is planned in the near future

Correct answer:
- Rearchitect: Architecture changes are needed to unlock cloud-native capabilities
- Rehost: Minimal business disruption is required and no modernization is planned in the near future
- Retire: The workload is redundant or low value and should be decommissioned
- Replatform: PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability

---

## Question 3/60

1 Point

What does a Log Analytics workspace provide?

Select the correct response(s):

1. A geographic location for the storage of collected log data
2. A scope for configuring settings such as pricing tier, retention, and data capping
3. Data isolation, so that different users can be granted different access rights
4. Automatic replication of collected log data to every Azure region

Correct answer:
- A geographic location for the storage of collected log data
- A scope for configuring settings such as pricing tier, retention, and data capping
- Data isolation, so that different users can be granted different access rights

---

## Question 4/60

1 Point

Which statements about soft delete for Azure Files are accurate?

Select the correct response(s):

1. The retention period is configurable between 1 and 365 days
2. The retention period is fixed at 30 days
3. It applies to NFS file shares as well as SMB file shares
4. It is enabled at the storage account level

Correct answer:
- The retention period is configurable between 1 and 365 days
- It is enabled at the storage account level

---

## Question 5/60

1 Point

Which endpoint types can be added to an Azure Traffic Manager profile?

Select the correct response(s):

1. Azure endpoints for services hosted in Azure, such as web apps and public IP address resources
2. External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure
3. Private endpoints exposed through Azure Private Link
4. Nested endpoints that reference a child Traffic Manager profile

Correct answer:
- Azure endpoints for services hosted in Azure, such as web apps and public IP address resources
- External endpoints for IPv4/IPv6 addresses, FQDNs, or services hosted outside Azure
- Nested endpoints that reference a child Traffic Manager profile

---

## Question 6/60

1 Point

Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

Select the correct response:

1. An application service principal with a client secret held in application configuration
2. A single privileged user account granted the Storage Blob Data Contributor role
3. A user-assigned managed identity shared by the virtual machines
4. A system-assigned managed identity on each virtual machine

Correct answer:
- A user-assigned managed identity shared by the virtual machines

---

## Question 7/60

1 Point

An offline database migration keeps live data continuously synchronized so that you can cut over to Azure at any time.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 8/60

1 Point

A customer is designing their Azure management group hierarchy for the first time. Which approach matches the design guidance given in the governance module?

Select the correct response:

1. Mirror the full organizational chart, creating a nested management group for every team
2. Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group
3. Create one management group per resource so that policy can be targeted precisely
4. Skip management groups and apply all policy and role assignments directly to each resource group

Correct answer:
- Keep the hierarchy reasonably flat and consider a single top-level management group beneath the tenant root group

---

## Question 9/60

1 Point

The Basic tier of Azure Service Bus supports both queues and topics with subscriptions.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 10/60

1 Point

When should you recommend Azure Bastion?

Select the correct response(s):

1. When administrators need to reach virtual machines across multiple peered virtual networks
2. When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS
3. When public web applications need protection from OWASP Top 10 vulnerabilities
4. When you want to stop exposing public IP addresses for RDP and SSH on your VMs

Correct answer:
- When administrators need to reach virtual machines across multiple peered virtual networks
- When RDP and SSH connections to Azure VMs must be made from the Azure portal over TLS
- When you want to stop exposing public IP addresses for RDP and SSH on your VMs

---

## Question 11/60

1 Point

Which workloads can be protected by Azure Backup as presented in the course?

Select the correct response(s):

1. Azure Files shares and Azure Managed Disks
2. On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent
3. SQL Server and SAP HANA databases running in Azure virtual machines
4. Continuous, near real-time replication of an Azure VM to a secondary region for regional failover

Correct answer:
- Azure Files shares and Azure Managed Disks
- On-premises files, folders, and system state through the Microsoft Azure Recovery Services (MARS) agent
- SQL Server and SAP HANA databases running in Azure virtual machines

---

## Question 12/60

1 Point

Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 13/60

1 Point

Match the Azure Storage redundancy option to the failure it is designed to withstand.

Match each item to a choice:

Items:
- Locally redundant storage (LRS)
- Zone-redundant storage (ZRS)
- Geo-redundant storage (GRS)
- Geo-zone-redundant storage (GZRS)

Choices:
- A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- A node within a single datacenter becoming unavailable
- An entire datacenter or availability zone in the primary region becoming unavailable
- A region-wide outage in the primary region, by replicating to a secondary region

Correct answer:
- Locally redundant storage (LRS): A node within a single datacenter becoming unavailable
- Zone-redundant storage (ZRS): An entire datacenter or availability zone in the primary region becoming unavailable
- Geo-redundant storage (GRS): A region-wide outage in the primary region, by replicating to a secondary region
- Geo-zone-redundant storage (GZRS): A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

---

## Question 14/60

1 Point

A regional web application requires Layer 7 load balancing with TLS termination, URL path-based routing to different backend pools, and protection against SQL injection and cross-site scripting. Which service should you recommend?

Select the correct response:

1. Azure NAT Gateway
2. Azure Traffic Manager
3. Azure Application Gateway with Web Application Firewall
4. Azure Load Balancer

Correct answer:
- Azure Application Gateway with Web Application Firewall

---

## Question 15/60

1 Point

Match the Azure Migrate tool to its usage.

Match each item to a choice:

Items:
- Database Assessment
- Web App Assessment
- Data Box
- Server Assessment

Choices:
- Assesses on-premises web apps and migrates them to Azure
- Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Moves large amounts of offline data to Azure
- Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure

Correct answer:
- Database Assessment: Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Web App Assessment: Assesses on-premises web apps and migrates them to Azure
- Data Box: Moves large amounts of offline data to Azure
- Server Assessment: Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure

---

## Question 16/60

1 Point

Match the Azure Migrate tool to its usage.

Match each item to a choice:

Items:
- Web App Assessment
- Server Assessment
- Data Box
- Database Assessment

Choices:
- Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Assesses on-premises web apps and migrates them to Azure
- Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs
- Moves large amounts of offline data to Azure

Correct answer:
- Web App Assessment: Assesses on-premises web apps and migrates them to Azure
- Server Assessment: Assesses physical servers and on-premises Hyper-V or VMware VMs in preparation for migration to Azure
- Data Box: Moves large amounts of offline data to Azure
- Database Assessment: Assesses on-premises SQL Server databases in preparation for migration to Azure SQL Database, Azure SQL Managed Instance, or SQL Server on Azure VMs

---

## Question 17/60

1 Point

Match each Azure governance construct to its purpose.

Match each item to a choice:

Items:
- Management group
- Resource group
- Resource tag
- Subscription

Choices:
- A container used to manage access, policy, and compliance across multiple subscriptions
- Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce
- A logical container that is a unit of management and scale, and also a billing boundary
- A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied

Correct answer:
- Management group: A container used to manage access, policy, and compliance across multiple subscriptions
- Resource group: A container holding related resources that share a lifecycle, to which RBAC, policy, and resource locks are applied
- Resource tag: Metadata applied for functional, classification, accounting, partnership, or purpose reasons, which policy can apply and enforce
- Subscription: A logical container that is a unit of management and scale, and also a billing boundary

---

## Question 18/60

1 Point

Match the Azure Storage redundancy option to the failure it is designed to withstand.

Match each item to a choice:

Items:
- Zone-redundant storage (ZRS)
- Geo-redundant storage (GRS)
- Locally redundant storage (LRS)
- Geo-zone-redundant storage (GZRS)

Choices:
- A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication
- An entire datacenter or availability zone in the primary region becoming unavailable
- A region-wide outage in the primary region, by replicating to a secondary region
- A node within a single datacenter becoming unavailable

Correct answer:
- Zone-redundant storage (ZRS): An entire datacenter or availability zone in the primary region becoming unavailable
- Geo-redundant storage (GRS): A region-wide outage in the primary region, by replicating to a secondary region
- Locally redundant storage (LRS): A node within a single datacenter becoming unavailable
- Geo-zone-redundant storage (GZRS): A zone failure in the primary region and a region-wide outage, by combining zone redundancy with geo-replication

---

## Question 19/60

1 Point

Azure Cosmos DB for Table and Azure Table Storage share the same table data model and expose the same create, delete, update, and query operations through their SDKs.

Select the correct response:

1. True
2. False

Correct answer:
- True

---

## Question 20/60

1 Point

A customer must move 200 TB of archive data into Azure as a one-time bulk transfer from a site with very limited WAN bandwidth. Which data migration path should you recommend?

Select the correct response:

1. ExpressRoute
2. Site-to-site VPN
3. Public internet transfer
4. Azure Data Box

Correct answer:
- Azure Data Box

---

## Question 21/60

1 Point

Which advantages does Azure Virtual WAN add over a self-managed hub-spoke topology?

Select the correct response(s):

1. Branch-to-Azure and branch-to-branch connectivity
2. Removal of any need for on-premises VPN devices or ExpressRoute circuits
3. Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
4. Full-meshed hubs among Azure virtual networks

Correct answer:
- Branch-to-Azure and branch-to-branch connectivity
- Mixed use of VPN Gateway and ExpressRoute connections, and user VPN to the site
- Full-meshed hubs among Azure virtual networks

---

## Question 22/60

1 Point

Under the Zero Trust guidance, which controls can be required once conditions such as user and role, device compliance, location, and client app have been evaluated?

Select the correct response(s):

1. Force a password reset
2. Permanently disable multifactor authentication for trusted office locations
3. Block legacy authentication
4. Require multifactor authentication

Correct answer:
- Force a password reset
- Block legacy authentication
- Require multifactor authentication

---

## Question 23/60

1 Point

System routes that Azure creates in a subnet route table can be edited directly after they are created.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 24/60

1 Point

How is an Azure landing zone described in the course?

Select the correct response:

1. A vault that stores recovery points for Azure and hybrid workloads
2. A billing container that groups subscriptions for chargeback reporting
3. A migration tool that discovers and assesses on-premises servers before a move to Azure
4. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

Correct answer:
- An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

---

## Question 25/60

1 Point

Immutable blob storage policies are configured at the container level and apply to all objects within that container.

Select the correct response:

1. True
2. False

Correct answer:
- True

---

## Question 26/60

1 Point

Match the data platform service to the role it plays.

Match each item to a choice:

Items:
- Azure Data Lake Storage
- Azure Synapse Analytics
- Azure Data Factory
- Azure Stream Analytics

Choices:
- Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse
- Identifies patterns in streamed video and sensor data before the results are visualized
- Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
- Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores

Correct answer:
- Azure Data Lake Storage: Scalable, cost-effective repository for large volumes of diverse formats such as JSON, CSV, and log files, optimized for big data analytics
- Azure Synapse Analytics: Integrated analytics platform combining data integration, enterprise data warehousing, big data analytics, and visualization; the evolution of Azure SQL Data Warehouse
- Azure Data Factory: Cloud-based ETL and data integration service that creates and schedules pipelines to ingest data from disparate stores
- Azure Stream Analytics: Identifies patterns in streamed video and sensor data before the results are visualized

---

## Question 27/60

1 Point

In the vCore-based purchasing model, which Azure SQL Database service tier is designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

Select the correct response:

1. Basic
2. Business Critical
3. Standard
4. General Purpose

Correct answer:
- Business Critical

---

## Question 28/60

1 Point

Match the monitoring or identity-governance capability to its description.

Match each item to a choice:

Items:
- Azure Monitor
- Log Analytics workspace
- Microsoft Entra ID Protection
- Access reviews

Choices:
- A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
- Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights
- Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
- Recurring review of group memberships, application access, and role assignments so that only the right people keep access

Correct answer:
- Azure Monitor: Collects data automatically from sources such as Windows events, Linux syslog, IIS logs, application text logs, and VM insights
- Log Analytics workspace: A container that sets the geographic location, access isolation, pricing tier, retention, and data capping for collected log data
- Microsoft Entra ID Protection: Detects, investigates, and remediates identity-based risks, feeding signals into Conditional Access or a SIEM
- Access reviews: Recurring review of group memberships, application access, and role assignments so that only the right people keep access

---

## Question 29/60

1 Point

How is an Azure landing zone described in the course?

Select the correct response:

1. A billing container that groups subscriptions for chargeback reporting
2. An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity
3. A migration tool that discovers and assesses on-premises servers before a move to Azure
4. A vault that stores recovery points for Azure and hybrid workloads

Correct answer:
- An infrastructure environment for hosting workloads, pre-provisioned through code, that implements foundational governance, security, networking, management, and identity

---

## Question 30/60

1 Point

Azure Front Door is a regional service that can only distribute traffic across backends inside a single Azure region.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 31/60

1 Point

Which capabilities does the StandardV2 NAT gateway SKU add over the Standard SKU?

Select the correct response(s):

1. Support for unsolicited inbound connections from the internet
2. Flow log support for outbound traffic analysis
3. Zone redundancy across all availability zones in a region
4. Removal of the requirement for any public IP address

Correct answer:
- Flow log support for outbound traffic analysis
- Zone redundancy across all availability zones in a region

---

## Question 32/60

1 Point

In the vCore-based purchasing model, which Azure SQL Database service tier is described as designed for OLTP applications with high transaction rates and low-latency I/O requirements, offering high resilience through several isolated replicas?

Select the correct response:

1. Business Critical
2. Basic
3. General Purpose
4. Standard

Correct answer:
- Business Critical

---

## Question 33/60

1 Point

Match the data classification to the Azure storage service used for it.

Match each item to a choice:

Items:
- Azure Cosmos DB
- Azure Blob Storage
- Azure Files
- Azure SQL Database

Choices:
- Structured relational data with a fixed shared schema of tables, rows, columns, and keys
- Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema
- SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
- Semi-structured data such as JSON documents whose fields differ from one record to the next

Correct answer:
- Azure Cosmos DB: Semi-structured data such as JSON documents whose fields differ from one record to the next
- Azure Blob Storage: Unstructured objects such as photos, videos, audio, and scanned documents, with no predefined schema
- Azure Files: SMB and NFS file shares that replace on-premises file servers and can be cached with Azure File Sync
- Azure SQL Database: Structured relational data with a fixed shared schema of tables, rows, columns, and keys

---

## Question 34/60

1 Point

Several virtual machines that are recycled frequently must all authenticate to the same Azure Storage account, and their permissions must stay consistent as instances come and go. Which identity should you recommend?

Select the correct response:

1. A system-assigned managed identity on each virtual machine
2. A single privileged user account granted the Storage Blob Data Contributor role
3. A user-assigned managed identity shared by the virtual machines
4. An application service principal with a client secret held in application configuration

Correct answer:
- A user-assigned managed identity shared by the virtual machines

---

## Question 35/60

1 Point

Match the Microsoft Entra capability to the requirement it addresses.

Match each item to a choice:

Items:
- Microsoft Entra ID
- Microsoft Entra External ID (external tenant)
- Microsoft Entra B2B
- Conditional Access

Choices:
- Collaborate securely with guest users and external business partners such as suppliers and vendors
- Bring signals together into if-then policy decisions that allow or block access, or require MFA
- Control how customers sign up, sign in, and manage their profiles in your applications
- Provide identity and access management for employees in a cloud or hybrid environment

Correct answer:
- Microsoft Entra ID: Provide identity and access management for employees in a cloud or hybrid environment
- Microsoft Entra External ID (external tenant): Control how customers sign up, sign in, and manage their profiles in your applications
- Microsoft Entra B2B: Collaborate securely with guest users and external business partners such as suppliers and vendors
- Conditional Access: Bring signals together into if-then policy decisions that allow or block access, or require MFA

---

## Question 36/60

1 Point

Which practices are recommended when designing an Azure Key Vault solution?

Select the correct response(s):

1. Turn on soft delete and purge protection
2. Restrict access with the vault firewall and virtual network service endpoints, granting least privilege
3. Grant every developer the Owner role on the production vault so that deployments never block
4. Separate key vaults by application, because a vault defines a security boundary

Correct answer:
- Turn on soft delete and purge protection
- Restrict access with the vault firewall and virtual network service endpoints, granting least privilege
- Separate key vaults by application, because a vault defines a security boundary

---

## Question 37/60

1 Point

ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 38/60

1 Point

Always On Failover Cluster Instance protects at the instance level, while Always On availability groups and log shipping protect at the database level.

Select the correct response:

1. True
2. False

Correct answer:
- True

---

## Question 39/60

1 Point

Match the messaging or eventing service to the scenario it best fits.

Match each item to a choice:

Items:
- Azure Event Hubs
- Azure Service Bus queue
- Azure Event Grid
- Azure Service Bus topic

Choices:
- A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
- Millions of camera and sensor events per second are streamed for real-time analysis and later storage
- Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
- Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message

Correct answer:
- Azure Event Hubs: Millions of camera and sensor events per second are streamed for real-time analysis and later storage
- Azure Service Bus queue: Orders must be buffered during a festival sale spike so that exactly one consumer processes each order
- Azure Event Grid: A blob-created event must be routed simultaneously to a function, a logic app, and a storage queue
- Azure Service Bus topic: Warehouse, finance, marketing, and customer service each need their own copy of a single published "Order created" message

---

## Question 40/60

1 Point

Match the cloud migration strategy to the business driver that leads to it.

Match each item to a choice:

Items:
- Rehost
- Retire
- Replatform
- Rearchitect

Choices:
- PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- The workload is redundant or low value and should be decommissioned
- Minimal business disruption is required and no modernization is planned in the near future
- Architecture changes are needed to unlock cloud-native capabilities

Correct answer:
- Rehost: Minimal business disruption is required and no modernization is planned in the near future
- Retire: The workload is redundant or low value and should be decommissioned
- Replatform: PaaS services with minimal code changes are wanted, to offload maintenance and improve reliability
- Rearchitect: Architecture changes are needed to unlock cloud-native capabilities

---

## Question 41/60

1 Point

Match the compute or integration service to the requirement it satisfies.

Match each item to a choice:

Items:
- Virtual machine scale sets
- Azure Logic Apps
- Azure Functions
- Azure Batch

Choices:
- Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule

Correct answer:
- Virtual machine scale sets: Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Azure Logic Apps: Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Azure Functions: Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Azure Batch: Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes

---

## Question 42/60

1 Point

Which situations are presented as good fits for Azure Container Instances (ACI)?

Select the correct response(s):

1. A large microservices platform that needs automatic cluster node and pod scaling
2. Rapidly provisioned development, test, or proof-of-concept environments
3. Short-lived processes such as scheduled batch or ETL jobs
4. Burst capacity that overflows from Azure Kubernetes Service

Correct answer:
- Rapidly provisioned development, test, or proof-of-concept environments
- Short-lived processes such as scheduled batch or ETL jobs
- Burst capacity that overflows from Azure Kubernetes Service

---

## Question 43/60

1 Point

The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

Select the correct response:

1. True
2. False

Correct answer:
- True

---

## Question 44/60

1 Point

Which statements about Azure Bastion are accurate?

Select the correct response(s):

1. It removes the need to expose RDP and SSH public IP addresses on your virtual machines
2. It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS
3. It removes the need for network security groups anywhere in the virtual network
4. It inspects HTTP traffic and blocks OWASP Top 10 attacks

Correct answer:
- It removes the need to expose RDP and SSH public IP addresses on your virtual machines
- It provides RDP and SSH connectivity to virtual machines directly in the Azure portal over TLS

---

## Question 45/60

1 Point

An application must hold more than 80 GB of queued messages, must track processing progress for an individual message so that a second worker can resume if the first one crashes, and requires server-side logs of all transactions executed against the queue. Which service should you recommend?

Select the correct response:

1. Azure Queue Storage
2. Azure Service Bus queue on the Premium tier
3. Azure Event Grid custom topic
4. Azure Event Hubs

Correct answer:
- Azure Queue Storage

---

## Question 46/60

1 Point

A production workload needs outbound-only internet connectivity that remains available if a single availability zone fails, supports IPv6 addressing, and produces flow logs for traffic analysis. Which option should you recommend?

Select the correct response:

1. A Standard NAT gateway
2. A public load balancer with outbound rules
3. An instance-level public IP address on each virtual machine
4. A StandardV2 NAT gateway

Correct answer:
- A StandardV2 NAT gateway

---

## Question 47/60

1 Point

Match the Azure virtual machine family to the workload it is optimized for.

Match each item to a choice:

Items:
- N family
- L family
- E family
- B family

Choices:
- Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
- Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
- Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers
- GPU-accelerated work such as AI model training, inference, and immersive visualization

Correct answer:
- N family: GPU-accelerated work such as AI model training, inference, and immersive visualization
- L family: Storage-optimized applications needing low latency, high throughput, and large local disk, such as Cassandra, MongoDB, and Redis
- E family: Memory-optimized work such as the SAP HANA application layer, large relational database servers, and in-memory analytics
- B family: Economical workloads that run at a low to moderate baseline CPU and occasionally burst higher, such as small dev/test and low-traffic web servers

---

## Question 48/60

1 Point

What does a Log Analytics workspace provide?

Select the correct response(s):

1. A geographic location for the storage of collected log data
2. A scope for configuring settings such as pricing tier, retention, and data capping
3. Automatic replication of collected log data to every Azure region
4. Data isolation, so that different users can be granted different access rights

Correct answer:
- A geographic location for the storage of collected log data
- A scope for configuring settings such as pricing tier, retention, and data capping
- Data isolation, so that different users can be granted different access rights

---

## Question 49/60

1 Point

Match the Traffic Manager routing method to the requirement it meets.

Match each item to a choice:

Items:
- Geographic
- Priority
- Performance
- Weighted

Choices:
- Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs
- Return the endpoint with the lowest measured network latency for the user's IP address range
- Split traffic across endpoints using weight coefficients
- Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable

Correct answer:
- Geographic: Direct users to specific endpoints based on the geographic location of their DNS query, to meet data sovereignty and localization needs
- Priority: Send all traffic to the highest-priority endpoint, falling back to the next endpoint if the primary becomes unavailable
- Performance: Return the endpoint with the lowest measured network latency for the user's IP address range
- Weighted: Split traffic across endpoints using weight coefficients

---

## Question 50/60

1 Point

Match the Microsoft Entra capability to the requirement it addresses.

Match each item to a choice:

Items:
- Microsoft Entra External ID (external tenant)
- Conditional Access
- Microsoft Entra B2B
- Microsoft Entra ID

Choices:
- Collaborate securely with guest users and external business partners such as suppliers and vendors
- Control how customers sign up, sign in, and manage their profiles in your applications
- Bring signals together into if-then policy decisions that allow access, block access, or require MFA
- Provide identity and access management for employees in a cloud or hybrid environment

Correct answer:
- Microsoft Entra External ID (external tenant): Control how customers sign up, sign in, and manage their profiles in your applications
- Conditional Access: Bring signals together into if-then policy decisions that allow access, block access, or require MFA
- Microsoft Entra B2B: Collaborate securely with guest users and external business partners such as suppliers and vendors
- Microsoft Entra ID: Provide identity and access management for employees in a cloud or hybrid environment

---

## Question 51/60

1 Point

ExpressRoute circuits carry traffic over the public internet, which is the reason a site-to-site VPN is recommended as a failover path.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 52/60

1 Point

A large enterprise application has its database, web front end, and networking managed by three different teams, each with its own security, compliance, and deployment lifecycle. Which resource group design should you recommend?

Select the correct response:

1. One resource group per Azure region, regardless of which team owns the component
2. A single resource group holding every resource, for simpler monitoring and clean-up
3. No resource groups at all, applying role assignments directly to each resource
4. Separate resource groups per component, so access control, governance, and deployment stay independent

Correct answer:
- Separate resource groups per component, so access control, governance, and deployment stay independent

---

## Question 53/60

1 Point

Contoso wants to lift and shift an on-premises SQL Server estate to Azure without redesigning its applications. The workload depends on SQL Server Agent, common language runtime (CLR), Database Mail, and distributed transactions, and the team does not want to patch an operating system. Which deployment option should you recommend?

Select the correct response:

1. Azure SQL Database, single database
2. SQL Server on Azure Virtual Machines
3. Azure Cosmos DB for NoSQL
4. Azure SQL Managed Instance

Correct answer:
- Azure SQL Managed Instance

---

## Question 54/60

1 Point

Match the hybrid connectivity option to the scenario it fits.

Match each item to a choice:

Items:
- Site-to-site VPN
- ExpressRoute with VPN failover
- Point-to-site VPN
- ExpressRoute

Choices:
- An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
- A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
- A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet
- A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails

Correct answer:
- Site-to-site VPN: An IPsec/IKE tunnel between an on-premises VPN device holding a public IP address and the Azure VPN gateway
- ExpressRoute with VPN failover: A private circuit in normal operation, with an encrypted tunnel taking over on a lower-bandwidth path if the circuit fails
- Point-to-site VPN: A secure connection started from an individual client computer, needing no on-premises VPN device or public IP address
- ExpressRoute: A private, dedicated circuit through a connectivity provider, up to 100 Gbps, that does not traverse the public internet

---

## Question 55/60

1 Point

An Azure NAT gateway permits unsolicited inbound connections from the internet, provided a network security group rule allows them.

Select the correct response:

1. True
2. False

Correct answer:
- False

---

## Question 56/60

1 Point

Match the compute or integration service to the requirement it satisfies.

Match each item to a choice:

Items:
- Virtual machine scale sets
- Azure Batch
- Azure Functions
- Azure Logic Apps

Choices:
- Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services
- Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse

Correct answer:
- Virtual machine scale sets: Automatically create VM instances from a central configuration and autoscale on host metrics, in-guest metrics, Application Insights, or a schedule
- Azure Batch: Run large-scale parallel and high-performance computing batch jobs across a managed pool of compute nodes
- Azure Functions: Event-driven, serverless blocks of compute-on-demand code that support a microservice design and promote code reuse
- Azure Logic Apps: Send an email notification through Office 365 when a specific event happens, and route orders across on-premises systems and cloud services

---

## Question 57/60

1 Point

Match the Azure network security service to its purpose.

Match each item to a choice:

Items:
- Azure Private Link
- Web Application Firewall
- Azure Firewall
- Network security group

Choices:
- Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both

Correct answer:
- Azure Private Link: Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- Web Application Firewall: Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Azure Firewall: A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Network security group: A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both

---

## Question 58/60

1 Point

Match the Azure network security service to its purpose.

Match each item to a choice:

Items:
- Network security group
- Web Application Firewall
- Azure Private Link
- Azure Firewall

Choices:
- Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols
- Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both

Correct answer:
- Network security group: A list of ACL rules, in separate inbound and outbound sets with unique priorities, that allows or denies traffic to subnets, NICs, or both
- Web Application Firewall: Centralized protection for web applications against exploits such as SQL injection and cross-site scripting, using managed rules for the OWASP Top 10
- Azure Private Link: Access to Azure PaaS services over a private endpoint in your virtual network, keeping traffic on the Microsoft network with no public internet exposure
- Azure Firewall: A cloud-native, highly available service giving inbound protection for non-HTTP/S protocols such as RDP, SSH, and FTP, and outbound protection for all ports and protocols

---

## Question 59/60

1 Point

Which statements about just-in-time (JIT) network access are accurate?

Select the correct response(s):

1. It permanently opens RDP and SSH to the corporate IP range
2. It works only with ports 3389 and 22
3. Management ports stay blocked until access is requested and approved
4. It integrates with network security groups and Azure Firewall

Correct answer:
- Management ports stay blocked until access is requested and approved
- It integrates with network security groups and Azure Firewall

---

## Question 60/60

1 Point

The serverless compute tier for Azure SQL Database is offered in the vCore purchasing model, in the General Purpose and Hyperscale service tiers.

Select the correct response:

1. True
2. False

Correct answer:
- True
