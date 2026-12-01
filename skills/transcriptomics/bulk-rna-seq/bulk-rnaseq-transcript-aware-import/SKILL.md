---
name: bulk-rnaseq-transcript-aware-import
description: "Import native transcript quantifications into gene-level counts with effective-length semantics and a supported differential-expression handoff."
---

Use for native Salmon quant.sf to gene-level inference handoff. First distinguish full-transcript abundance estimates from3prime-tagged/UMI counts. Preserve raw quantifications, quantifier/reference versions, transcript IDs and a complete unique transcript-to-gene map. Estimated NumReads may be fractional; do not round them into alleged observed read counts or pass TPM as count data.

Require exact sample identifiers/order, sample metadata and declared count representation. The local intake checks reject duplicate transcript mappings, missing map coverage, sample-order mismatch and duplicate sample IDs, and validate numeric finite nonnegative values plus positive effective lengths. Version suffix/bar stripping must be an explicit reconciled mapping policy, not a silent cleanup. File/value checks cannot authenticate a mislabeled data source; retain native lineage and hashes.

Use tximport's native gene summarization. For the default countsFromAbundance='no' route, preserve counts, abundance and abundance-weighted sample-specific gene lengths together. Compare gene sums to a keyed manual aggregation; test a controlled multi-isoform switch to expose length behavior that a one-transcript-per-gene example cannot check.

For full-transcript bulk data, choose one supported route: original estimated counts with length-aware offsets, or abundance-derived counts such as lengthScaledTPM without a second length offset. Avoid correcting twice. For edgeR's offset route, normalize the length matrix by each gene's geometric mean, compute effective library sizes from length-adjusted counts and composition normalization, combine into log offsets and use scaleOffset. Preserve filtering, design rank, retained genes and exact offsets.

For 3′-tagged/UMI assays, full-transcript length correction can introduce bias.

An import/aggregation check on a single library does not qualify differential expression. Deterministically generated count examples and inferential replicates are not extra donors or independent biological replication. Isoform-switching controls test representation/offset handling; they do not establish a biological discovery benchmark.

The source illustrative case has no inferential replicates. dropInfReps=TRUE is an explicit bounded choice; uncertainty propagation, tximeta reference recognition and DESeq2 are not natively qualified by this procedure. Preserve inferential replicates when the actual question requires them. Reload the serialized handoff and retain keyed numeric exports for audit.

Read [public source metadata](../../../../citations/by-skill/bulk-rnaseq-transcript-aware-import.md) for the qualified illustrative case, accepted outputs and citation passages.

Paper-specific provenance and bounded interpretation: [source-located decisions](../../../../references/guide-daf8074659b5006f.md). documented context remains limited to the original operation and dataset.

Retain transcript estimates and abundance-weighted sample-specific gene effective lengths. When auditing length behavior, use an explicit multi-isoform switch: an exon-union gene length cannot substitute for changed transcript usage. Distinguish differential total gene output from transcript-usage change and do not promise the paper's extreme-DTU FDR behavior for every dataset. Return keyed counts/abundance/length, offset-or-scaled-count policy, serialized handoff and applicable inference limits.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-transcript-aware-import.md)
