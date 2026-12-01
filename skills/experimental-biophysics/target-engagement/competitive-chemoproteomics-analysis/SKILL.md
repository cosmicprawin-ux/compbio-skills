---
name: competitive-chemoproteomics-analysis
description: "Use for interpreting competitive ABPP or affinity-enrichment proteomics, including probe-signal ratios, site mapping, abundance confounding and specificity controls."
---

# Competitive chemoproteomics and site evidence

Define the experiment grain before analysis: peptide/site-level probe labeling, protein-level enrichment and total-proteome abundance are different measurements. Preserve exact compound/probe structures, covalent versus reversible mode, pretreatment and labeling times, concentrations, intact-cell/lysate context, labeling direction, enrichment controls, MS acquisition/search version, sequence database and replicate identities.

Map a quantified peptide/site to the exact protein sequence and isoform. Retain residue modifications, site localization confidence, shared peptides, protein groups and decoy/contaminant filters. A gene symbol alone does not establish a unique labeled residue. Withhold site-specific claims for ambiguous localization or shared-peptide mapping.

Declare ratio direction explicitly. In vehicle-over-treated probe labeling, a larger ratio is compatible with competition; reversing heavy/light labels reverses the raw label ratio. Keep raw intensities and label-swap provenance. Evaluate loading, batch, missingness, probe concentration/reactivity and total-protein abundance; do not introduce arbitrary pseudocounts or convert an unobserved value into complete occupancy. A competition ratio is not automatically the fraction bound, a Kd or a kinetic inhibition constant.

Fit biological replicate contrasts with a documented statistical/noise model and multiplicity family. Inspect effect size and consistency, not only adjusted significance. Do not treat multiple peptides from one sample as independent biological replicates or average inconsistent sites into a protein effect without a stated model. Optional imputation must be flagged; retain unimputed matrices and test sensitivity.

Require controls appropriate to the mechanism: vehicle/probe-only and enrichment background, inactive or related analogues when available, orthogonal engagement, and site mutation with expression/function controls where justified. Reduced labeling may reflect abundance loss, accessibility, reactive chemistry or indirect changes. Biochemical inhibition and phenotypic rescue remain distinct follow-up evidence.

Return a peptide/site/protein evidence ledger, ratio orientation, mapping ambiguity, abundance comparison, replicate design and qualified selectivity panel. The historical ABPP publisher capture is a subscription preview; its metadata/abstract is not a full protocol. The open 2026 method provides a concrete, specialized example rather than a universal analysis recipe.

## Sources and qualification

Read [public source metadata](../../../../citations/by-skill/competitive-chemoproteomics-analysis.md) for version-specific references and limitations. Use the separate execution profile for tested commands and native scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/competitive-chemoproteomics-analysis.md)
