---
name: single-cell-pseudobulk-construction
description: "Construct auditable sample-by-cell-type pseudobulk counts using exact identities, safe aggregation and explicit sparse-group exclusions."
---

# Single cell pseudobulk construction

Require a source-supported raw read/UMI count representation plus exact cell, feature, biological sample, donor, condition and cell-type metadata. Provider-declared counts and integer-like values are separate evidence; do not reverse normalized/SCT/integrated values into counts. Preserve the original processed feature universe and source-derived labels.

Join metadata by exact cell IDs rather than row order. Preserve source barcode suffixes and scope donor/sample identifiers to their study. Define the aggregation unit explicitly, usually biological sample-condition-celltype with donor pairing retained. Do not sum independent biological replicates, or merge repeated samples, merely because labels match. Capture partition is not a substitute for biological sample; unavailable exact capture lineage stays unknown.

Validate values before casting and avoid float32 accumulation for conservation. Sum counts using safe integer arithmetic and retain the full feature mapping. Enumerate observed groups, possible groups, cell support and exclusions; a missing group is not a measured zero-expression sample. Apply declared support thresholds with dataset-specific justification, without manufacturing cells or pseudoreplicates.

Export the matrix with aligned sample metadata, count/feature identities, grouping/exclusion rules and full total accounting. Do not materialize unobserved groups as genuine samples. Zero eligible units is a valid stopping result. Confirm actual pairing, rank and residual df before inference.

Read [public source metadata](../../../../citations/by-skill/single-cell-pseudobulk-construction.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

Return observed/possible group support, exclusions and exact count accounting alongside aligned pseudobulk samples. Zero eligible groups is a valid handoff outcome that withholds the proposed fit. The 124 observed versus 128 possible groups must not be filled into fictitious zero-expression samples.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-pseudobulk-construction.md)
