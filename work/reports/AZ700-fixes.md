# AZ-700: fixes applied on 25 December 2026

Small corrections to option explanations, answers, stems and options, each with the page that says so. The authors of the lesson rewrite flagged them, and every one was checked against that page before it went in. A plain misprint has `source: none`. No answer changed. One verdict changed, on the owner's decision: AZ700-119, the last block in this file.

## AZ700-220
part: option c1
old: Create a new NIC for VMI.
new: Create a new NIC for VM1.
source: none
why: Typo, the stem names the machine VM1.

## AZ700-220
part: option c4
old: Stop vM1.
new: Stop VM1.
source: none
why: Typo in the VM name.

## AZ700-136
part: stem
old: an on-premises DNS server named Server that
new: an on-premises DNS server named Server1 that
source: none
why: Typo, the requirements call the same server Server1.

## AZ700-367
part: exp p2c
old: The exhibit lists it as 20.231.231.174 (the option has a dot missing).
new: The exhibit lists it as 20.231.231.174.
source: https://learn.microsoft.com/en-us/azure/vpn-gateway/tutorial-site-to-site-portal
why: The option now has its dots; Learn says the local network gateway takes "the public IP address of the VPN device" on-premises.

## AZ700-114
part: exp c2
old: You then filter for the category <code>DDoSMitigationReports</code>, which holds the attack vectors, traffic totals and dropped packets for each attack.
new: The category <code>DDoSMitigationReports</code> holds attack details, but Learn scheduled its retirement for around mid-August 2026, with <code>DDoSMitigationFlowLogs</code> as the replacement.
source: https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-view-diagnostic-logs
why: Learn says the service "stops emitting this log category on or around mid-August 2026" and to rebuild from DDoSMitigationFlowLogs.

## AZ700-119
part: exp p2c
old: A static route also beats a learned route for the same prefix.
new: Learn says static routes can't send traffic to an NVA inside the hub, though, so this is the closest fit.
source: https://learn.microsoft.com/en-us/azure/virtual-wan/static-routes
why: Learn says static routes "can't be used to direct traffic to a Network Virtual Appliance (NVA)" deployed in the hub.

## AZ700-119
part: answer
old: For the second, its pages show static routes with a virtual network connection or Azure Firewall as the next hop, and don't show an NVA inside the hub.
new: For the second, Learn says static routes can't direct traffic to an NVA deployed in the hub, and only routing intent can.
source: https://learn.microsoft.com/en-us/azure/virtual-wan/static-routes
why: Learn says for hub NVAs "the only supported method of directing traffic is through routing intent and policies".

## AZ700-119
part: walkthrough
old: Learn backs static routes toward a network connection or Azure Firewall, and it doesn't back one toward an appliance in the hub.
new: Learn says a static route can't direct traffic to an appliance in the hub, and only routing intent can.
source: https://learn.microsoft.com/en-us/azure/virtual-wan/static-routes
why: Learn says for hub NVAs "the only supported method of directing traffic is through routing intent and policies".

## AZ700-197
part: walkthrough
old: **Connection troubleshoot needs no agent now.** Connection monitor still does.
new: **Connection troubleshoot's agent is unclear.** Learn's overview calls it agentless, and its FAQ still lists the extension. Connection monitor needs it.
source: https://learn.microsoft.com/en-us/azure/network-watcher/frequently-asked-questions
why: The FAQ says Connection monitor, Packet capture and Connection troubleshoot "require the Network Watcher extension"; the overview says agentless.

## AZ700-236
part: option c3
old: In a Hub1, create a VPN site
new: In Hub1, create a VPN site
source: none
why: Typo, stray "a" before the hub name.

## AZ700-236
part: option c4
old: In a Hub1, create a connection
new: In Hub1, create a connection
source: none
why: Typo, stray "a" before the hub name.

## AZ700-236
part: option c2
old: In a Hub1, create a VPN gateway
new: In Hub1, create a VPN gateway
source: none
why: Typo, stray "a" before the hub name.

## AZ700-395
part: stem
old: `MinChildEndpoint = 2`
new: `MinChildEndpoints = 2`
source: https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-nested-profiles
why: Learn names the setting: "the MinChildEndpoints parameter".

## AZ700-395
part: exp p1d
old: <i>MinChildEndpoint = 2</i>
new: <i>MinChildEndpoints = 2</i>
source: https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-nested-profiles
why: Learn names the setting: "the MinChildEndpoints parameter".

## AZ700-395
part: walkthrough
old: <i>MinChildEndpoint = 2</i>
new: <i>MinChildEndpoints = 2</i>
source: https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-nested-profiles
why: Learn names the setting: "the MinChildEndpoints parameter".

## AZ700-395
part: exam
old: <i>MinChildEndpoint = 2</i>
new: <i>MinChildEndpoints = 2</i>
source: https://learn.microsoft.com/en-us/azure/traffic-manager/traffic-manager-nested-profiles
why: Learn names the setting: "the MinChildEndpoints parameter".

## AZ700-192
part: option c3
old: AzurFirewellRescurceGroup
new: AzureFirewallResourceGroup
source: none
why: Garbled resource group name.

## AZ700-119
part: verification
old: confirmed
new: disputed
source: https://learn.microsoft.com/en-us/azure/virtual-wan/static-routes
why: The owner's decision on 25 December 2026. The source keys static routes for the NVA1 requirement. Learn says static routes can't direct traffic to an NVA deployed in the hub, and that routing intent is the only supported way. Routing intent would take VNet2's traffic through NVA1 too. The explanations for routing intent and static routes under that requirement, the answer, "Back to this question" and the card now give each reading to its source. The card gained "In the exam", and the page joined the sources. The graded answer is the same.
