---
name: drug-combination-response-review
description: "Review explicit-dose drug-combination matrices with declared response direction, repeated-record handling and transparent Bliss/HSA references."
---

# Review drug-combination responses

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Preserve drug identities, cell/assay context, doses, units, response direction, controls and replicate identifiers. Do not infer concentration axes from row order or silently repair an ambiguous export.
2. Establish whether response means viability or inhibition and how controls define the scale. Declare any vehicle normalization. Keep source normalization assumptions visible when the upstream assay cannot be independently audited.
3. Inspect repeated dose cells before analysis. Identical control copies and differing combination measurements need different interpretation; neither supplies independence merely by appearing as multiple rows. Retain raw values, counts and ranges. The tested derived view uses an explicit per-cell median with independence unverified.
4. Match measured single-agent controls at each combination dose. The tested helper requires a complete matrix and does not fit/impute missing single-agent values.
5. Compute reference models with explicit conventions. For inhibition fractions A and B, Bliss expects A+B−AB; HSA expects max(A,B). Differences from the observed combination are reported in percentage points. Models may disagree and are not interchangeable definitions of efficacy.
6. Keep out-of-range normalized responses visible. Report results per matched context, aggregation and eligible cells. Formal replicate inference, Loewe/ZIP, model fitting and clinical efficacy need separate evidence.

Build a reversible raw-to-summary map for any declared median/count/range view. Direct Bliss/HSA arithmetic needs complete compatible measured single-agent controls and the same response convention; retain missing, conflicting or ineligible cells. This is distinct from fitted package synergy scores or empirical efficacy.

## Additional decision checks

- For combination response and assay-interference evidence, read [public source metadata](../../../../citations/by-skill/drug-combination-response-review.md). For interaction/interference reviews preserve source normalization, replicate dependence, assay context and model definitions.

These checks preserve the original native/evidence scope.

## Retained interpretation checks

For interaction/interference reviews preserve source normalization, replicate dependence, assay context and model definitions. Structural alerts are hypotheses for follow-up; calculated Bliss/HSA values depend on the response convention and do not establish clinical synergy.

## Historical qualification

Preserve raw repeated dose-cell measurements through any reversible summary. Repeated controls do not establish independent replication. Reject malformed/ambiguous axes for the affected use and keep conflicts, exclusions and normalization context explicit.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/drug-combination-response-review.md)
