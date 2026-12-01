---
name: single-cell-differential-state
description: "Analyze within-cell-type condition effects using biological replication, explicit paired designs, tested-feature universes and FDR interpretation."
---

# Single cell differential state

Read the [public source metadata](../../../../citations/by-skill/single-cell-differential-state.md) before applying these additions. Preserve its prior input contracts, numerical checks, rejected cases and qualified scope.

Aggregate within genuine biological replicate and cell type, retaining donor-condition keys and pairing. Random cell partitions or shuffled donor assignments do not create biological replicates. Compare condition effects using a replicate-aware model matched to the real design. Audit cell-to-donor lineage and aggregation conservation, unique sample metadata and design rank; explicitly record excluded donor-celltype combinations. [DA-R02](../../../../references/guide-20314eb7c5f9bd1f.md)

Consult [paper decisions and limits](../../../../references/guide-20314eb7c5f9bd1f.md) before interpreting a source result as portable guidance. The new checks are source/controlled-artifact qualification, not a model, simulation, biological or clinical performance benchmark.

## Bounded revision

Before constructing each cell-type count matrix, separate observed eligible donor-condition groups, observed groups excluded for cell support, and groups with no retained cells. Keep these states and n_cells in the sample receipt. An absent cell-type sample is unavailable expression evidence; filling its whole profile with zero invents a measurement. Individual zero counts inside an eligible observed pseudobulk remain valid counts.

Align the actual retained columns and metadata by exact keys, then recount donors, conditions and paired support for that cell type and check the proposed contrast/design. The archived20-cell cutoff is an operational illustrative case rule, not a universal support threshold. Declare the multiplicity family: adjustment over genes within each cell type differs from adjustment across all tested gene–cell-type pairs. Preserve both the filtered/tested universe and the chosen local/global adjustment; a within-type adjusted P value does not by itself establish pooled global FDR control. A complete-pair analysis uses complete pairs; other legitimate replicate-aware designs need their own estimability and missingness assessment rather than a blanket complete-pair prohibition. Exclusions can change the population/estimand and may be condition-related.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-differential-state.md)
