# AZ-104: fixes applied on 25 December 2026

Small corrections to option explanations, answers, stems and options, each with the page that says so. The authors of the lesson rewrite flagged them, and every one was checked against that page before it went in. A plain misprint has `source: none`. No answer and no verdict changed.

## AZ104-087
part: exp c4
old: The role also can't delete the account or anything it contains.
new: Learn describes that access as read and write, and says the role can't delete the account or a resource in it.
source: https://learn.microsoft.com/en-us/azure/role-based-access-control/built-in-roles/storage
why: Learn says the role "will not let you delete or create a storage account or contained resource" but allows "read/write access to all data" through the keys.

## AZ104-433
part: stem
old: (Azure AD) obtains a different company and adding the new employees to Azure Active Directory (Azure AD), you are informed
new: (Azure AD), you are informed
source: none
why: Removes a repeated clause that garbles the sentence.

## AZ104-434
part: stem
old: (Azure AD) obtains a different company and adding the new employees to Azure Active Directory (Azure AD), you are informed
new: (Azure AD), you are informed
source: none
why: Removes a repeated clause that garbles the sentence.

## AZ104-435
part: stem
old: (Azure AD) obtains a different company and adding the new employees to Azure Active Directory (Azure AD), you are informed
new: (Azure AD), you are informed
source: none
why: Removes a repeated clause that garbles the sentence.

## AZ104-419
part: stem
old: an Azure Directory (Azure AD) tenant
new: an Azure Active Directory (Azure AD) tenant
source: none
why: Restores the missing word in the product name.

## AZ104-420
part: stem
old: an Azure Directory (Azure AD) tenant
new: an Azure Active Directory (Azure AD) tenant
source: none
why: Restores the missing word in the product name.

## AZ104-421
part: stem
old: an Azure Directory (Azure AD) tenant
new: an Azure Active Directory (Azure AD) tenant
source: none
why: Restores the missing word in the product name.

## AZ104-422
part: stem
old: an Azure Directory (Azure AD) tenant
new: an Azure Active Directory (Azure AD) tenant
source: none
why: Restores the missing word in the product name.

## AZ104-375
part: option c6
old: files shares and tables only
new: file shares and tables only
source: none
why: Plain typo.

## AZ104-165
part: answer
old: Its documented setup for this exact scenario is gateway transit, a pair of checkboxes on the peering. That isn't offered, so the routing option is the best fit.
new: Its documented hub setup is gateway transit, set on the peering. That isn't offered, and it excludes Basic gateways, the only size Learn lists for static routing. So the routing option is the best fit.
source: https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-peering-gateway-transit
why: The transit page says "all VPN Gateway SKUs except the Basic SKU", and the VPN FAQ table lists policy-based (static routing) gateways on Basic only.

## AZ104-379
part: option c2
old: network s gateway
new: network's gateway
source: none
why: Missing apostrophe.

## AZ104-248
part: answer
old: **DNS zones that you can link to VNET1:**:
new: **DNS zones that you can link to VNET1**:
source: https://learn.microsoft.com/en-us/azure/dns/private-dns-virtual-network-links
why: Punctuation only, a doubled colon.

part: answer
old: **DNS zones to which VM1 can automatically register:**:
new: **DNS zones to which VM1 can automatically register**:
source: https://learn.microsoft.com/en-us/azure/dns/private-dns-virtual-network-links
why: Punctuation only, a doubled colon.

## AZ104-402
part: answer
old: **You can enable auto registration for Link2.**:
new: **You can enable auto registration for Link2**:
source: https://learn.microsoft.com/en-us/azure/dns/private-dns-virtual-network-links
why: Punctuation only, a period before the colon.

part: answer
old: **You can add a virtual network link for VNET1 to Zone3.com.**:
new: **You can add a virtual network link for VNET1 to Zone3.com**:
source: https://learn.microsoft.com/en-us/azure/dns/private-dns-virtual-network-links
why: Punctuation only, a period before the colon.

part: answer
old: **You can add a virtual network link for VNET2 to Zone1.com and enable auto registration.**:
new: **You can add a virtual network link for VNET2 to Zone1.com and enable auto registration**:
source: https://learn.microsoft.com/en-us/azure/dns/private-dns-virtual-network-links
why: Punctuation only, a period before the colon.
