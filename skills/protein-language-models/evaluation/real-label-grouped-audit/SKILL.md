---
name: real-label-grouped-audit
description: "Audit frozen protein mutation predictions against measured labels with complete source-bound mutation identity, original protected roles and posthoc grouped uncertainty. Use for archival evaluation, not fitting or independent-family generalization."
---

# Frozen real-label grouped audit — reviewed variant

Use the [public source metadata](../../../../citations/by-skill/real-label-grouped-audit.md), [public source metadata](../../../../citations/by-skill/real-label-grouped-audit.md) and [public source metadata](../../../../citations/by-skill/real-label-grouped-audit.md). This variant retains the original grouped method and adds a corrected reusable identity binder after independent review.

Before scoring, hash-bind the authoritative source and join by record, original role, parent, WT, position, WT residue, mutant residue and label. Derive the expected mutant sequence from the authoritative WT/position/mutant residue. A self-consistent alternate substitution under the same record ID must fail.

Input identity binding does not verify measured endpoints, sign or units. Keep the measured-endpoint join and unit/sign checks as separate required evidence. Do not replace the scientific chain with a schema or binding-consistency pass.

For proteolysis-derived folding-stability labels, preserve the measured kinetic evidence and the model-derived unfolding free energy as distinct quantities. Declare the label release and processing version, including censoring or clipping. In the archived target, delta-delta-G is unfolding-G(WT) minus unfolding-G(mutant), in kcal/mol, so positive is destabilizing. The original assay paper uses a stabilizing-positive difference in its figures. Map the actual formula instead of copying a symbol or sign convention across datasets.

Reopen both WT and mutant endpoints under the selected processing version. Keep earlier index values and later clipped values separate unless their equality is actually verified. A named assay's strict-interior filter is a version-specific example rather than a universal eligibility rule. The proteolysis-to-thermodynamic interpretation assumes suitable cooperative unfolding, equilibration relative to cleavage, an applicable unfolded-state cleavage model and an identifiable assay range. A successful numeric join establishes consistency with the selected artifacts; it does not establish all those physical assumptions. [Original assay methods, dynamic range and limitations](https://doi.org/10.1038/s41586-023-06328-6)

Keep original training, checkpoint-selection validation and protected test roles. This is posthoc frozen evaluation only. Protected test labels cannot supply fitting, calibration, thresholds or model selection. Historical validation is not unused calibration. No designated unused calibration role exists here.

Preserve original exclusions. Count rows, parent IDs, exact WT sequences, group sizes and exact cross-role overlaps. Parent identifiers and exact WT groups are not independently validated homology families. For multiple mutations per WT, resample complete exact-WT blocks with the same draws across frozen models; state mutation weighting, seed, replicates and interval method. Preserve sign/permutation diagnostics without selecting thresholds. The original2,000-draw posthoc intervals omit unresolved homology dependence and measurement uncertainty; small model differences do not establish external superiority.

The original four prediction columns, checkpoint choices and test roles stay frozen. This refinement runs no model, fitting, calibration or metric-based selection. Its test evidence addresses source identity/role binding only.

## Practical contract and result

It has no portable caller-supplied authority manifest. Keep the original full endpoint/unit/sign audit and2,000-draw exact-WT bootstrap alongside it. Return source-bound mutation/role results, original metric/exclusion receipts and group dependence limits; do not present binder success as endpoint verification.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/real-label-grouped-audit.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/real-label-grouped-audit.md)
