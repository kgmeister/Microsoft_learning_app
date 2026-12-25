# AZ-305: fixes applied on 25 December 2026

Small corrections to option explanations, answers, stems and options, each with the page that says so. The authors of the lesson rewrite flagged them, and every one was checked against that page before it went in. A plain misprint has `source: none`. No answer and no verdict changed.

## AZ305-050
part: stem
old: monitoring solution for App. The
new: monitoring solution for App1. The
source: none
why: Typo, the app is App1.

## AZ305-191
part: option c1
old: tenant of Contoso. create
new: tenant of Contoso, create
source: none
why: Typo, a period stands where a comma belongs.

## AZ305-191
part: option c4
old: Fabnkam
new: Fabrikam
source: none
why: Typo.

## AZ305-335
part: stem
old: Microsoft Power Bl
new: Microsoft Power BI
source: none
why: Typo, lowercase L for a capital I.

## AZ305-057
part: option p2b
old: Spark pool Azure Synapse
new: Spark pool in Azure Synapse
source: none
why: Missing "in", which the twin option has.

## AZ305-060
part: exp c1
old: Learn also marks the tool as deprecated.
new: Learn says the tool retired on 16 July 2025.
source: https://learn.microsoft.com/en-us/sql/dma/dma-overview?view=sql-server-ver17
why: Learn says DMA "is retired from July 16, 2025".

## AZ305-080
part: exp p2c
old: Learn also set 1 October 2026 as the end date for this older policy type in ID Protection.
new: This older policy type in ID Protection also retired on 1 October 2026, according to Learn.
source: https://learn.microsoft.com/en-us/entra/id-protection/concept-identity-protection-policies
why: Learn says the legacy risk policies "are retiring on October 1, 2026", and that date has passed.

## AZ305-126
part: exp yes
old: Storage2 is a standard account in East US,
new: Storage2 is in East US and nothing marks it as premium,
source: https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
why: Learn says premium storage accounts "aren't supported" and standard ones are; the table never says "standard".

## AZ305-126
part: answer
old: because it's a standard storage account in East US.
new: because it's in East US and the table doesn't mark it as premium.
source: https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
why: Learn rules out premium accounts only; the table never says "standard".

## AZ305-126
part: walkthrough
old: storage2 is a standard account in East US, the same region as DB1: Yes.
new: storage2 is in East US, the same region as DB1, and nothing marks it as premium: Yes.
source: https://learn.microsoft.com/en-us/azure/azure-monitor/platform/diagnostic-settings
why: Learn rules out premium accounts only; the table never says "standard".

## AZ305-083
part: exp c5
old: Pools with inter-node communication are limited to 50 nodes.
new: Inter-node pools have a node cap: Learn's parallel tasks page says 50, and its quota page says 100 or 80.
source: https://learn.microsoft.com/en-us/azure/batch/batch-quota-limit
why: The quota table gives "100" (Batch service mode) and "80" (subscription mode); the parallel tasks page says "limited to 50 compute nodes".

part: answer
old: a pool whose nodes talk to each other stops at 50 nodes, so each node has to do more at once.
new: a pool whose nodes talk to each other has a node cap (50 on one Learn page, 100 or 80 on another), so each node has to do more at once.
source: https://learn.microsoft.com/en-us/azure/batch/batch-quota-limit
why: Quota table says "100" and "80"; https://learn.microsoft.com/en-us/azure/batch/batch-parallel-node-tasks says "50".

## AZ305-168
part: exp p1b
old: <b>Fails the network test: Learn says Accelerated Networking has no effect on NC sizes.</b> NC is a GPU series, made for compute-heavy jobs such as model training. SQL Server gains nothing from a graphics processor here, so NC misses <i>Support SR-IOV</i> and works against <i>Minimize costs</i> as well.
new: <b>Wrong series: NC rents you a GPU that SQL Server doesn't need.</b> NC is made for compute-heavy jobs such as model training, so it works against <i>Minimize costs</i>. Learn's overview says NC sizes don't support Accelerated Networking, but its NC_A100_v4 page lists it as supported.
source: https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nca100v4-series
why: The size page lists "Accelerated Networking | Supported"; the overview page says NC and NV "don't support Accelerated Networking".

part: exp p1c
old: <b>Same problem: NV sizes don't support Accelerated Networking, which is where SR-IOV comes from.</b> NV is the GPU series for virtual desktops, video encoding and rendering. A database server has no picture to draw, so you'd rent a graphics card for nothing and still miss the networking requirement.
new: <b>Same problem: NV adds a graphics card that a database server doesn't need.</b> NV is the GPU series for virtual desktops, video encoding and rendering, so it works against <i>Minimize costs</i>. Learn's overview says NV sizes don't support Accelerated Networking, but its NVadsA10 v5 page lists it as supported.
source: https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nvadsa10v5-series
why: The size page lists "Accelerated Networking | Supported"; the overview page says the opposite for NV.

part: answer
old: because NC and NV are GPU sizes that don't support Accelerated Networking.
new: because NC and NV are GPU sizes, and SQL Server doesn't need a GPU.
source: https://learn.microsoft.com/en-us/azure/virtual-machines/sizes/gpu-accelerated/nca100v4-series
why: Some NC sizes list Accelerated Networking as "Supported", so the blanket claim is too strong.

## AZ305-236
part: exp p1b
old: Learn's Azure SQL overview also lists it at up to 16 TB, which is below DB1's 30 TB.
new: Size alone doesn't settle it: Learn's overview says up to 16 TB, and its limits page gives Next-gen General Purpose up to 32 TB.
source: https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/resource-limits?view=azuresql
why: The limits table shows "32 TB for 32, 40, 64, 80 vCores" for Next-gen General Purpose; the overview says "Up to 16 TB".
