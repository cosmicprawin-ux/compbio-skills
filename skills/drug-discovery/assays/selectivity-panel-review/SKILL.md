---
name: selectivity-panel-review
description: "Review sparse compound–target selectivity panels, assay comparability and censored potency ratios without treating missing measurements as inactivity."
---

# Review selectivity-panel evidence

1. Map compounds to exact chemical states and targets to species/construct identities. Preserve activity, assay, document and target identifiers and distinguish technical replicates from independent measurements.
2. Keep endpoint, relation, value and units together. IC50, Ki, Kd, percentage inhibition and cellular response are not interchangeable. A common source document or unit alone does not establish matched assays.
3. Review ATP/substrate conditions, constructs, cofactors, incubation/readout and measurement range before comparing targets. For kinases, apparent IC50 can depend on ATP relative to each kinase's Km. Mark unreviewed comparability explicitly.
4. Build a sparse panel with measured, censored and unknown cells. An absent measurement is not an inactive target. Preserve duplicate/conflicting measurements rather than selecting the most favorable ratio.
5. If comparability is supported, declare ratio orientation. The tested helper uses IC50_off / IC50_on; larger values favor the declared on-target within those assay conditions. Propagate censoring into bounds and retain strict versus inclusive relations.
6. Report panel coverage and unresolved comparability alongside any ratios or selectivity metric. Do not nominate a selective compound from unmeasured targets or incomparable assay readouts.

Preserve sparse panel cells and require explicit reviewed assay/endpoint comparability before exact or censored IC50 ratio arithmetic. Record an unbounded upper ratio as unbounded with a reason, not as a fabricated finite number. No panel/ranking helper or biological selectivity result is supplied.

[Runtime, measured panel and illustrative controls](../../../../references/guide-62d369503b7ba749.md) separates real public evidence from arithmetic illustrative case.

## Applying the evidence to the requested task

A sparse panel inventory can be completed before assay comparability is resolved. Withhold only the unsupported cross-target ratio or ranking; keep measured, censored and unknown cells visible. Neither mixed-target arithmetic nor unit controls establish cellular engagement.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/selectivity-panel-review.md)
