<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located decision records

Locally authored paraphrases from selected full-text passages; full papers and supplements were not comprehensively appraised. No paper result is represented as newly reproduced.

## DA-R02 — Pseudobulk must preserve real biological replicates.

Source: Confronting false discoveries in single-cell differential expression; DOI 10.1038/s41467-021-25960-2.

Decision: Aggregate within genuine biological replicate and cell type, retaining donor-condition keys and pairing. Random cell partitions or shuffled donor assignments do not create biological replicates. Compare condition effects using a replicate-aware model matched to the real design.

Diagnostic: Audit cell-to-donor lineage and aggregation conservation, unique sample metadata and design rank; explicitly record excluded donor-celltype combinations.

Failure: Using a bulk DE package on individual cells or arbitrary cell bags and treating the package name as protection against pseudoreplication.

Limit: This study supports accounting for biological-replicate variance; it does not imply pseudobulk universally beats every valid mixed model, nor that every estimable sparse design has adequate power.
