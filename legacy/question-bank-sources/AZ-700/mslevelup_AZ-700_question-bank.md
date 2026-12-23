# MS Level Up AZ-700 Question Bank

## Notes

- Questions: 60
- Answer source: portal answer key for 8/60. All other answers confirmed correct at post-review.
- Repeat pair: 34/60 and 48/60 (same options, different order).
- Open flags: none.
- Typos corrected from the portal text:
  - 1/60: "targeted for global users" to "targeted at global users".
  - 6/60: "with description" to "with its description".
  - 13/60: "zones,?" to "zones?".
  - 29/60: "Help them matching" to "Help them match".

---

## Question 1/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your Azure cloud engineering team is designing the networking layer for a new e-commerce platform targeted at global users. The architects need a component that facilitates seamless communication between the web servers hosting the site and users browsing from the internet. Which Azure Virtual Network capability supports this requirement?

**Options:**

1. Routing network traffic
2. Communication with the Internet
3. Filtering network traffic
4. Communication between on-premises resources

**Correct answer:**

- Option 2: Communication with the Internet

---

## Question 2/60

**Type:** True/false

**Instruction:** Select the correct response:

ExpressRoute provides secure, private network connections to Azure that circumvent the public internet entirely. Is this correct?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 3/60

**Type:** Single-select

**Instruction:** Select the correct response:

A large retail portal is suffering downtime traced back to overwhelming UDP floods and spoofed traffic attacks. Which DDoS attack type is likely?

**Options:**

1. Volumetric attack
2. Resource (app) layer attack
3. Protocol attack

**Correct answer:**

- Option 1: Volumetric attack

---

## Question 4/60

**Type:** Single-select

**Instruction:** Select the correct response:

With a path-based routing rule configured in Application Gateway, how is the backend pool selected?

**Options:**

1. Each URL path maps to a specific backend pool
2. Requests distributed randomly across backend pools
3. One backend pool manages all requests
4. Listener determines backend pool directly without rules

**Correct answer:**

- Option 1: Each URL path maps to a specific backend pool

---

## Question 5/60

**Type:** True/false

**Instruction:** Select the correct response:

The operations team expects Azure Load Balancer to by default keep client sessions sticky to backend VMs.  
Is this correct?

**Options:**

1. True
2. False

**Correct answer:**

- Option 2: False

---

## Question 6/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Your team documents redirection types in the Application Gateway. Match each redirection method with its description.

**Items:**

1. Path-based redirection
2. Redirect to external site
3. Global redirection

**Choices:**

1. Redirects traffic to an external URL or domain
2. Redirects all traffic from one listener to another
3. Enforces HTTPS on specific URL patterns (e.g., /checkout/*)

**Correct answer:**

- Path-based redirection: Enforces HTTPS on specific URL patterns (e.g., /checkout/*)
- Redirect to external site: Redirects traffic to an external URL or domain
- Global redirection: Redirects all traffic from one listener to another

---

## Question 7/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

To configure request routing in Application Gateway properly, which elements must be defined?

**Options:**

1. Health Probe
2. Backend Pool
3. Listener
4. Rule Type (Basic or Path-based)

**Correct answer:**

- Option 2: Backend Pool
- Option 3: Listener
- Option 4: Rule Type (Basic or Path-based)

---

## Question 8/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

Configuring Microsoft Peering requires various parameters. Which are mandatory?

**Options:**

1. Shared key
2. Routing registry name
3. Advertised public prefixes
4. Peer ASN

**Correct answer:**

- Option 2: Routing registry name
- Option 3: Advertised public prefixes
- Option 4: Peer ASN

---

## Question 9/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

Your team is setting up Standard SKU Public IP addresses for a worldwide financial reporting platform. Which of these characteristics apply to the Standard SKU?

**Options:**

1. Supports dynamic allocation
2. Secure by default
3. Allows availability zone selection
4. Always uses static allocation

**Correct answer:**

- Option 2: Secure by default
- Option 3: Allows availability zone selection
- Option 4: Always uses static allocation

---

## Question 10/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Your billing team struggles with ExpressRoute terms. Help them match each billing or configuration concept to its description.

**Items:**

1. Metered Data Plan
2. Pricing Flexibility
3. Premium Add-on
4. Gateway Size Limitation
5. Unlimited Data Plan

**Choices:**

1. Fixed monthly fee covers all data transfer
2. Can be increased without service interruption
3. Charges per GB for outbound; inbound is free
4. Enables global connectivity beyond region
5. Pricing varies by geographic region and zone

**Correct answer:**

- Metered Data Plan: Charges per GB for outbound; inbound is free
- Pricing Flexibility: Pricing varies by geographic region and zone
- Premium Add-on: Enables global connectivity beyond region
- Gateway Size Limitation: Can be increased without service interruption
- Unlimited Data Plan: Fixed monthly fee covers all data transfer

---

## Question 11/60

**Type:** True/false

**Instruction:** Select the correct response:

You want to force HTTPS only on the /cart/* section of a website via Azure Application Gateway path-based redirection. Is this possible?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 12/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

For a banking app, Azure DDoS Protection must defend against SYN floods, reflection attacks, and distinguish genuine clients. Which capabilities are useful?

**Options:**

1. Always-on traffic monitoring
2. Protocol-aware traffic inspection
3. Application Gateway WAF
4. Adaptive real-time tuning

**Correct answer:**

- Option 1: Always-on traffic monitoring
- Option 2: Protocol-aware traffic inspection
- Option 4: Adaptive real-time tuning

---

## Question 13/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

Which DNS record types are most commonly used for Azure DNS zones?

**Options:**

1. NS
2. A / AAAA
3. CNAME
4. PTR

**Correct answer:**

- Option 2: A / AAAA
- Option 3: CNAME

---

## Question 14/60

**Type:** True/false

**Instruction:** Select the correct response:

The marketing team manages multiple Azure subscriptions across regions and wonders if they can reuse the same domain name for DNS zones in separate subscriptions or resource groups. Is this possible?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 15/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

The cloud infrastructure team at a financial services company is about to deploy a new Azure environment. They require Azure Virtual Network capabilities that allow secure, efficient communication among different resource tiers and integration with on-premises systems.  
Which of the following Azure Virtual Network features should they leverage?

**Options:**

1. Communication between Azure resources
2. Filtering network traffic
3. Application deployment
4. Routing network traffic

**Correct answer:**

- Option 1: Communication between Azure resources
- Option 2: Filtering network traffic
- Option 4: Routing network traffic

---

## Question 16/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

While configuring redirection on Application Gateway, which HTTP status codes can be used?

**Options:**

1. 304 Not Modified
2. 307 Temporary Redirect
3. 301 Permanent Redirect
4. 308 Permanent Redirect
5. 302 Found
6. 303 See Other

**Correct answer:**

- Option 2: 307 Temporary Redirect
- Option 3: 301 Permanent Redirect
- Option 5: 302 Found
- Option 6: 303 See Other

---

## Question 17/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your compliance team is learning about baseline definitions in the Microsoft Cloud Security Benchmark while auditing services. What best defines a baseline?

**Options:**

1. A predefined set of user permissions
2. A generic cloud security checklist
3. A set of manual policy review steps
4. Implementation of a control on an Azure service

**Correct answer:**

- Option 4: Implementation of a control on an Azure service

---

## Question 18/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your company is migrating its main public web applications to Azure. The IT team needs a managed DNS hosting service that integrates tightly with Microsoft infrastructure for reliable name resolution. What should they use?

**Options:**

1. Azure Front Door
2. Azure App Gateway
3. Azure Traffic Manager
4. Azure DNS

**Correct answer:**

- Option 4: Azure DNS

---

## Question 19/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

While provisioning Public IPs for the customer-facing portal, which configurations must be defined upfront?

**Options:**

1. IP version (IPv4 or IPv6)
2. IP address assignment method (Dynamic or Static)
3. DNS zone
4. SKU (Basic or Standard)

**Correct answer:**

- Option 1: IP version (IPv4 or IPv6)
- Option 2: IP address assignment method (Dynamic or Static)
- Option 4: SKU (Basic or Standard)

---

## Question 20/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

The cloud architect reviews ExpressRoute circuit billing and capacity planning. Which statements about circuit/billing handling are true?

**Options:**

1. Gateway upgrades happen without outages
2. Bandwidth options must be picked on provisioning
3. You can reduce gateway size anytime without impact
4. Pricing is uniform across zones

**Correct answer:**

- Option 1: Gateway upgrades happen without outages
- Option 2: Bandwidth options must be picked on provisioning

---

## Question 21/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your enterprise IT team is establishing VPN connectivity between Azure VNets and your corporate data center for a hybrid cloud solution. Which connection type fits this scenario best?

**Options:**

1. ExpressRoute
2. VNet-to-VNet
3. Point-to-site (SSL)
4. Site-to-site (IPsec)

**Correct answer:**

- Option 4: Site-to-site (IPsec)

---

## Question 22/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Your DNS admin is documenting key Azure DNS concepts for the team. Match each DNS term to its description.

**Items:**

1. CNAME Record
2. DNS Zone
3. Name Server
4. Azure DNS Delegation

**Choices:**

1. Responds to queries with actual IP addresses
2. Uses Azure name servers to resolve DNS externally
3. Maps one domain to another (alias)
4. A file that contains DNS records for a domain

**Correct answer:**

- CNAME Record: Maps one domain to another (alias)
- DNS Zone: A file that contains DNS records for a domain
- Name Server: Responds to queries with actual IP addresses
- Azure DNS Delegation: Uses Azure name servers to resolve DNS externally

---

## Question 23/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Your team is documenting ExpressRoute capabilities for network architects. Match each capability with its description.

**Items:**

1. Bandwidth options
2. ExpressRoute Premium Add-on
3. ExpressRoute Global Reach
4. Layer 3 connectivity

**Choices:**

1. Enables global Azure region connectivity
2. Connects on-premises sites via Microsoft backbone
3. Operates at IP routing level with redundancy
4. Selectable throughput from 50 Mbps to 100 Gbps

**Correct answer:**

- Bandwidth options: Selectable throughput from 50 Mbps to 100 Gbps
- ExpressRoute Premium Add-on: Enables global Azure region connectivity
- ExpressRoute Global Reach: Connects on-premises sites via Microsoft backbone
- Layer 3 connectivity: Operates at IP routing level with redundancy

---

## Question 24/60

**Type:** Single-select

**Instruction:** Select the correct response:

During ExpressRoute Private Peering setup, your network team needs to assign on-premises subnets that do not belong to Azure VNet address space. Which peering are they configuring?

**Options:**

1. Private Peering
2. Microsoft Peering
3. Global Reach Peering
4. VPN Peering

**Correct answer:**

- Option 1: Private Peering

---

## Question 25/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your enterprise connectivity team is planning to connect the on-prem data center to Azure with premium performance and predictable throughput. Which is a key benefit of ExpressRoute relative to VPN over the internet?

**Options:**

1. Uses public internet for routing
2. Supports only up to 1 Gbps bandwidth
3. Provides low redundancy connections
4. Offers predictable, high-throughput connectivity

**Correct answer:**

- Option 4: Offers predictable, high-throughput connectivity

---

## Question 26/60

**Type:** True/false

**Instruction:** Select the correct response:

Azure DDoS Protection can differentiate between malicious and legitimate traffic during network-layer attacks. Is this true?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 27/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your global news media company wants their Azure public IPs to be accessible across multiple Azure regions for higher availability and global reach. Which tier should you select?

**Options:**

1. Tier: Regional
2. Allocation method: Dynamic
3. SKU: Basic
4. Tier: Global

**Correct answer:**

- Option 4: Tier: Global

---

## Question 28/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Match Microsoft Defender for Cloud components to their descriptions to facilitate audit preparation.

**Items:**

1. Recommendation Pane
2. Compliance Dashboard
3. Severity Score Indicator
4. Azure Security Benchmark

**Choices:**

1. Lists issues and actions to improve compliance
2. Highlights risk levels of non-compliant resources
3. Security guidance aligned to Microsoft benchmarks
4. Shows control status across compliance standards

**Correct answer:**

- Recommendation Pane: Lists issues and actions to improve compliance
- Compliance Dashboard: Shows control status across compliance standards
- Severity Score Indicator: Highlights risk levels of non-compliant resources
- Azure Security Benchmark: Security guidance aligned to Microsoft benchmarks

---

## Question 29/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Your network team needs help in documenting peering configuration requirements. Help them match each peering type or attribute with its description.

**Items:**

1. MD5 Shared Key
2. Advertised Prefixes
3. Microsoft Peering
4. VLAN ID
5. Private Peering

**Choices:**

1. Mandatory for both peering types to establish BGP
2. Uses registered public prefixes from RIR/IRR
3. Requires on-premises subnets outside Azure VNet
4. Provided for Microsoft Peering for BGP routes
5. Optional for BGP authentication

**Correct answer:**

- MD5 Shared Key: Optional for BGP authentication
- Advertised Prefixes: Provided for Microsoft Peering for BGP routes
- Microsoft Peering: Uses registered public prefixes from RIR/IRR
- VLAN ID: Mandatory for both peering types to establish BGP
- Private Peering: Requires on-premises subnets outside Azure VNet

---

## Question 30/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your security team wants VMs in Azure to access Azure Storage securely over Azure's backbone network, avoiding public internet. Which feature should they configure?

**Options:**

1. Service Endpoints
2. Application Gateway
3. Network Security Groups
4. Azure Bastion

**Correct answer:**

- Option 1: Service Endpoints

---

## Question 31/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

The DevOps team is designing IP addressing strategies for Azure VNets for a retail analytics environment. They want to choose valid private IP assignment methods compatible with Azure VNets.  
Which of the following methods are valid?

**Options:**

1. Public
2. Static
3. Dynamic
4. Shared

**Correct answer:**

- Option 2: Static
- Option 3: Dynamic

---

## Question 32/60

**Type:** True/false

**Instruction:** Select the correct response:

DDoS Network Protection secures subnets while DDoS IP Protection targets individual IPs. Is this correct?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 33/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your application team deploys an Application Gateway and must specify how the gateway accepts user traffic through ports and protocols. Which component defines this?

**Options:**

1. Backend Pool
2. Rule
3. HTTP/HTTPS Listener
4. HTTP Setting

**Correct answer:**

- Option 3: HTTP/HTTPS Listener

---

## Question 34/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

When designing session persistence for the Azure Load Balancer for an online gaming service, which options are valid?

**Options:**

1. Client IP
2. None
3. Port only
4. Client IP and protocol

**Correct answer:**

- Option 1: Client IP
- Option 2: None
- Option 4: Client IP and protocol

---

## Question 35/60

**Type:** True/false

**Instruction:** Select the correct response:

As part of setting up virtual machines for a real-time analytics platform, the Azure admin wants the simplest way to assign private IPs without manual intervention. Azure should automatically assign the private IP from the subnet range unless specified.  
Is this behavior true?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 36/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

During ExpressRoute solution design, which features support global connectivity and MPLS integration for a multinational logistics firm?

**Options:**

1. Integration with MPLS networks
2. Global connectivity with Premium add-on
3. Redundancy through Layer 2 connectivity
4. Connectivity across on-premises sites using Global Reach

**Correct answer:**

- Option 1: Integration with MPLS networks
- Option 2: Global connectivity with Premium add-on
- Option 4: Connectivity across on-premises sites using Global Reach

---

## Question 37/60

**Type:** True/false

**Instruction:** Select the correct response:

With an unlimited data plan on ExpressRoute, inbound and outbound data transfers are included at no additional charge under a flat monthly fee. Is this true?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 38/60

**Type:** Single-select

**Instruction:** Select the correct response:

After creating a new DNS zone for an event booking portal, the domain must be globally resolvable immediately. What is the next mandatory step?

**Options:**

1. Register the domain in Azure Active Directory
2. Assign a public IP address
3. Update the parent domain registrar with Azure name servers
4. Create a private endpoint

**Correct answer:**

- Option 3: Update the parent domain registrar with Azure name servers

---

## Question 39/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

You're delegating management of a customer domain to Azure DNS. Which actions are necessary to ensure successful delegation?

**Options:**

1. Manually enter NS records in Azure AD
2. Update the parent domain registrar with Azure name servers
3. Register NS records in the parent zone for child domains
4. Use all four Azure name servers provided

**Correct answer:**

- Option 2: Update the parent domain registrar with Azure name servers
- Option 3: Register NS records in the parent zone for child domains
- Option 4: Use all four Azure name servers provided

---

## Question 40/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

Your security team wants to implement network security controls to detect or prevent malicious traffic. Which controls should they deploy?

**Options:**

1. NS-3: Deploy firewall at enterprise network edge
2. NS-4: Deploy IDS/IPS
3. NS-5: Deploy DDoS protection
4. NS-2: Secure cloud services with network controls

**Correct answer:**

- Option 1: NS-3: Deploy firewall at enterprise network edge
- Option 2: NS-4: Deploy IDS/IPS
- Option 3: NS-5: Deploy DDoS protection

---

## Question 41/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Match Application Gateway components to their functions to help the cloud team with configuration knowledge.

**Items:**

1. HTTP Setting
2. Backend Pool
3. Web Application Firewall (WAF)
4. Rule
5. Frontend IP Config

**Choices:**

1. How traffic is forwarded (protocol/port)
2. Stores backend server list
3. Makes gateway accessible on an IP and port
4. Applies security rules to incoming traffic
5. Routing logic from listener to backend

**Correct answer:**

- HTTP Setting: How traffic is forwarded (protocol/port)
- Backend Pool: Stores backend server list
- Web Application Firewall (WAF): Applies security rules to incoming traffic
- Rule: Routing logic from listener to backend
- Frontend IP Config: Makes gateway accessible on an IP and port

---

## Question 42/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

Your team configures Service Endpoints for the subnet connecting to multiple Azure services, aiming for secure routing. Which statements are true?

**Options:**

1. Provide secure routing over Azure backbone
2. Applied at the NSG level
3. Restrict access by VNet and subnet
4. Allow public IPs direct access to services

**Correct answer:**

- Option 1: Provide secure routing over Azure backbone
- Option 3: Restrict access by VNet and subnet

---

## Question 43/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Your security team is defining troubleshooting steps for VPN setup issues during compliance audits. Match troubleshooting actions with their primary purposes.

**Items:**

1. Use diagnostic VPN Gateway logs
2. Verify Azure gateway health probe
3. Check shared key and peer IPs
4. Validate on-premises VPN device and PFS settings

**Choices:**

1. Verify VPN config and IP endpoints
2. Detect connection or tunnel errors
3. Ensure secure and compatible key exchange settings
4. Confirm Azure gateway operational status

**Correct answer:**

- Use diagnostic VPN Gateway logs: Detect connection or tunnel errors
- Verify Azure gateway health probe: Confirm Azure gateway operational status
- Check shared key and peer IPs: Verify VPN config and IP endpoints
- Validate on-premises VPN device and PFS settings: Ensure secure and compatible key exchange settings

---

## Question 44/60

**Type:** Single-select

**Instruction:** Select the correct response:

The infrastructure team configures Azure Standard Load Balancer to expose port 80 of web servers behind a public IP. What does the load balancer rule do?

**Options:**

1. Monitors VM health for performance
2. Maps a frontend IP and port to backend VMs and ports
3. Maps a private IP directly to a NAT gateway
4. Reserves an IP address for DNS lookup

**Correct answer:**

- Option 2: Maps a frontend IP and port to backend VMs and ports

---

## Question 45/60

**Type:** Single-select

**Instruction:** Select the correct response:

The network team is configuring an internal load balancer for a back-end application in Azure that must use a private IP address. Where should the engineer configure this IP?

**Options:**

1. DNS Zone
2. Front-end configuration
3. NIC
4. Backend pool

**Correct answer:**

- Option 2: Front-end configuration

---

## Question 46/60

**Type:** Matching

**Instruction:** Match each item to a choice:

Your fintech security team maps DDoS attack types to their characteristics. Match the type to the description.

**Items:**

1. Protocol Attack
2. Volumetric Attack
3. Resource (app) Attack

**Choices:**

1. Targets Layer 7 with HTTP/S, SQL injection, scripting
2. Exploits protocol weaknesses at Layers 3 & 4
3. Floods bandwidth with spoofed/amplified traffic

**Correct answer:**

- Protocol Attack: Exploits protocol weaknesses at Layers 3 & 4
- Volumetric Attack: Floods bandwidth with spoofed/amplified traffic
- Resource (app) Attack: Targets Layer 7 with HTTP/S, SQL injection, scripting

---

## Question 47/60

**Type:** Single-select

**Instruction:** Select the correct response:

Post VPN setup, your team is unable to route traffic between Azure VNet and on-premises network. You suspect routing is misconfigured. Where should you check first?

**Options:**

1. NSG rules on virtual machines
2. Azure Key Vault access policies
3. Azure Front Door logs
4. UDRs and NSGs on the VPN gateway subnet

**Correct answer:**

- Option 4: UDRs and NSGs on the VPN gateway subnet

---

## Question 48/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

When designing session persistence for the Azure Load Balancer for an online gaming service, which options are valid?

**Options:**

1. None
2. Client IP and protocol
3. Port only
4. Client IP

**Correct answer:**

- Option 1: None
- Option 2: Client IP and protocol
- Option 4: Client IP

Repeat of 34/60.

---

## Question 49/60

**Type:** Matching

**Instruction:** Match each item to a choice:

While designing an Azure network architecture for a healthcare provider, you need to configure private IP addresses correctly for different Azure resources as per compliance requirements.  
Match each Azure resource with its method for private IP address association.

**Items:**

1. Application Gateway
2. Internal Load Balancer
3. Virtual Machine

**Choices:**

1. Front-end configuration
2. NIC (Network Interface Card)
3. Front-end configuration

**Correct answer:**

- Application Gateway: Front-end configuration
- Internal Load Balancer: Front-end configuration
- Virtual Machine: NIC (Network Interface Card)

---

## Question 50/60

**Type:** Single-select

**Instruction:** Select the correct response:

You want to ensure that traffic reaches an Azure VM securely with NSG rules at both subnet and NIC level. Which is true about effective NSG rules?

**Options:**

1. NIC rules override subnet rules
2. Matching allow rules needed at both subnet and NIC
3. Rules are shared between subnet and NIC
4. NSGs apply only to outbound traffic

**Correct answer:**

- Option 2: Matching allow rules needed at both subnet and NIC

---

## Question 51/60

**Type:** Single-select

**Instruction:** Select the correct response:

The DevOps team wants to redirect all HTTP requests to HTTPS globally across the Application Gateway without setting individual path redirects. Which redirect option should they configure?

**Options:**

1. Path-based redirection
2. Custom probe redirection
3. Redirect to external site
4. Global redirection

**Correct answer:**

- Option 4: Global redirection

---

## Question 52/60

**Type:** Single-select

**Instruction:** Select the correct response:

A telecom company requires deploying a critical multi-zone Azure workload with high availability across fault domains. Which Public IP SKU should they select to enable zone-redundancy?

**Options:**

1. Static SKU
2. Standard SKU
3. Basic SKU
4. Dynamic SKU

**Correct answer:**

- Option 2: Standard SKU

---

## Question 53/60

**Type:** Single-select

**Instruction:** Select the correct response:

An enterprise security architect must implement controls to guard against DNS-based attacks like spoofing and cache poisoning. Which Microsoft Cloud Security Benchmark control should be prioritized?

**Options:**

1. NS-6: Deploy web application firewall
2. NS-10: Ensure Domain Name System (DNS) security
3. NS-4: Deploy IDS/IPS
4. NS-7: Simplify network security configuration

**Correct answer:**

- Option 2: NS-10: Ensure Domain Name System (DNS) security

---

## Question 54/60

**Type:** True/false

**Instruction:** Select the correct response:

Your network team is setting up a Site-to-Site VPN tunnel linking Azure to the corporate data center, requiring authentication for the encrypted tunnel. A pre-shared key (PSK) is necessary to establish this connection. Is this true?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True

---

## Question 55/60

**Type:** Single-select

**Instruction:** Select the correct response:

An enterprise with variable monthly data transfer prefers to minimize costs during low usage periods and avoid inbound data charges. What billing option fits this?

**Options:**

1. Metered data plan
2. Premium add-on
3. Pay-as-you-go
4. Unlimited data plan

**Correct answer:**

- Option 1: Metered data plan

---

## Question 56/60

**Type:** Matching

**Instruction:** Match each item to a choice:

For audit documentation, you're mapping network security controls to objectives. Match controls to primary goals.

**Items:**

1. Separate workloads across zones
2. Minimize attack surface on web apps
3. Prevent exposure from unnecessary protocols
4. Provide early intrusion detection

**Choices:**

1. NS-4: Deploy IDS/IPS
2. NS-8: Detect and disable insecure services and protocols
3. NS-1: Establish network segmentation boundaries
4. NS-6: Deploy web application firewall

**Correct answer:**

- Separate workloads across zones: NS-1: Establish network segmentation boundaries
- Minimize attack surface on web apps: NS-6: Deploy web application firewall
- Prevent exposure from unnecessary protocols: NS-8: Detect and disable insecure services and protocols
- Provide early intrusion detection: NS-4: Deploy IDS/IPS

---

## Question 57/60

**Type:** Single-select

**Instruction:** Select the correct response:

Your security team wants protection for individual public IPs on Azure behind a load balancer. Which Azure DDoS protection feature supports this granularity?

**Options:**

1. Manual mitigation configuration
2. Cloud-native only protection
3. DDoS IP Protection
4. Subnet-level protection

**Correct answer:**

- Option 3: DDoS IP Protection

---

## Question 58/60

**Type:** Multi-select

**Instruction:** Select the correct response(s):

Azure network engineers are troubleshooting intermittent VPN connectivity issues for the banking sector infrastructure. What actions help identify and fix the VPN issues?

**Options:**

1. Check User Defined Routes (UDRs) and Network Security Groups (NSGs) on the gateway subnet
2. Validate VPN throughput to a VNet
3. Utilize Azure DevOps pipelines
4. Use Network Watcher for diagnostics

**Correct answer:**

- Option 1: Check User Defined Routes (UDRs) and Network Security Groups (NSGs) on the gateway subnet
- Option 2: Validate VPN throughput to a VNet
- Option 4: Use Network Watcher for diagnostics

---

## Question 59/60

**Type:** True/false

**Instruction:** Select the correct response:

Using a basic routing rule, your Application Gateway configuration requires multiple backend pools to handle different URL paths.  
Is this true or false?

**Options:**

1. True
2. False

**Correct answer:**

- Option 2: False

---

## Question 60/60

**Type:** True/false

**Instruction:** Select the correct response:

When setting up Microsoft Peering, the customer must provide publicly registered subnets verified via RIR or IRR. Is this statement accurate?

**Options:**

1. True
2. False

**Correct answer:**

- Option 1: True
