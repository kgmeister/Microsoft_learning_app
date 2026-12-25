# AI-200: fixes applied on 25 December 2026

Small corrections to option explanations, answers, stems and options, each with the page that says so. The authors of the lesson rewrite flagged them, and every one was checked against that page before it went in. A plain misprint has `source: none`. No answer and no verdict changed.

## AI200-009
part: exp c2
old: Put the filtered property first and the sorted one second.
new: Put the filtered property first and the sorted one second, and list documentType first in the ORDER BY too, so the two line up.
source: https://learn.microsoft.com/en-us/azure/cosmos-db/index-policy
why: Learn's table marks a filter plus ORDER BY on only the other property as "No" for a (filter, sort) composite index.

## AI200-163
part: exp c4
old: so it skips most of the comparisons. The option's <i>Oat</i> is a garbled "flat".
new: so it skips most of the comparisons.
source: https://learn.microsoft.com/en-us/azure/cosmos-db/vector-search
why: The option now reads "flat", so the garble note is stale; the page lists the "flat", "quantizedFlat" and "diskANN" index types.
