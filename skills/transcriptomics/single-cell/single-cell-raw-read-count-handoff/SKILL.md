---
name: single-cell-raw-read-count-handoff
description: "Validate chemistry-aware single-cell barcode/UMI reads through native gene counting and a keyed raw/filtered matrix handoff."
---

Use when starting from barcoded reads, rather than a precomputed expression matrix. Require declared capture chemistry, read roles, barcode/UMI positions and lengths, orientation, compatible whitelist, reference FASTA/GTF and annotation version. A name containing10X does not establish those settings. Preserve original read identifiers, qualities and raw inputs. Separate technical lanes from biological donors.

For STARsolo simple droplet input, inspect the actual cDNA/barcode read order; common3prime layouts may use R2 then R1. Choose barcode/UMI positions, whitelist and counting/reference settings from the actual assay, not a generic chemistry label or controlled example. Record native software/version and whitelist provenance separately; a synthetic layout check is not assay qualification.

Before counting, verify paired record names/counts, sequence/quality lengths, explicit geometry, whitelist identities and compatible reference/annotation. Do not trim barcode/UMI segments as ordinary cDNA. These local contracts do not automatically establish all real-world intake correctness.

Retain native correction and deduplication settings. The qualified path uses unique1MM whitelist rescue and1MM_CR UMI collapse. The source requires exact supporting reads for1MM barcode rescue. Compare a prespecified read/molecule ledger to the keyed native matrix; inspect native CR/CB and UR/UB tags so aggregate equality cannot conceal dropped correction cases.

Keep raw and filtered outputs distinct. CellRanger2.2 knee-style filtering with expected2 is qualified only as controlled mechanics here. It is not EmptyDrops_CR validation, rare-cell sensitivity or evidence for an experimental cell count. A filtered-only archive cannot reconstruct all original empty droplets.

Export feature IDs, barcodes, counts, reference provenance and native logs together. Store unnormalized UMI counts and preserve their sparse values and keys through H5AD reload. Features-by-barcodes in MatrixMarket becomes cells-by-features in AnnData.

Hand off donor/condition metadata separately to existing pseudobulk skills. Cells and corrected barcodes are not biological replicates. UMI gene counts from3prime assays do not acquire a full-transcript length offset merely because the bulk-import skill also exists.

Read [public source metadata](../../../../citations/by-skill/single-cell-raw-read-count-handoff.md) for the qualified illustrative case, accepted outputs and citation passages.

## Practical result and retained limits

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-raw-read-count-handoff.md)
