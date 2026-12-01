---
name: single-cell-intake-provenance
description: "Audit single-cell count objects, barcode/sample/donor roles, count representation and feature/reference provenance before analysis."
---

Establish whether the input is FASTQ, an unfiltered droplet matrix, filtered cells, or a processed AnnData/SingleCellExperiment object. Record assay/chemistry, reference/annotation and stable feature namespace only when supported. Raw read/UMI counts, corrected estimates, normalized/log values, SCT residuals and embeddings are different representations. A field named raw is a snapshot, not proof of unnormalized molecules.

Join cell metadata by exact identity. Keep original barcodes and suffixes; use capture-scoped keys for raw multi-capture intake. A barcode reused in another capture is possible, while a duplicate within one capture needs resolution. Keep source-study scope for donor IDs and separate donor, biological sample, condition, capture, library and run. Missing capture identity blocks capture-dependent calling; a processed count comparison can remain conditional when donor/sample and global cell identities are known. Never fill missing capture/donor IDs just to pass a validator.

Validate shape/orientation, sparse storage, duplicate features, count state, finite/nonnegative values and the importer's feature mapping. Preserve gene IDs alongside display symbols; making symbols unique must retain the original mapping. Validate values before integer conversion; accumulate count conservation in a safe integer representation. Record source-declared count origin separately from numerical count-like behavior.

Output an intake/provenance report, exact keyed metadata map, count-layer/feature manifest and endpoint-specific unknowns. Leave transformed-as-raw, ambiguous sample joins and unidentifiable contrasts unaccepted. Use the companion QC skill for cell flags and the pseudobulk skill for donor-level aggregation.

Read [public source metadata](../../../../citations/by-skill/single-cell-intake-provenance.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

Return the exact cell/feature/sample metadata maps and declared layers, preserving source count provenance separately from integer-like values. Missing capture lineage can block capture-dependent calling while a conditional processed comparison remains possible when biological sample/donor and global cell keys are supported.

## AnnData schema migration boundary

For an intentional AnnData0.13 migration, pin schema as well as package version.0.13.0 (2026-07-07) removes the constructor dtype argument and AnnData.concatenate, makes .X copy-on-write and includes .X as layers[None]; Zarr dependency/write defaults also change. Do not assume edits of a sliced .X propagate to the parent or that every layers key is a named biological count representation. Reopen exports and compare keyed counts, feature/cell axes and intended edits. This does not alter historical H5AD qualification. [Versioned release notes](https://github.com/scverse/anndata/blob/0.13.4/docs/release-notes/0.13.0.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-intake-provenance.md)
