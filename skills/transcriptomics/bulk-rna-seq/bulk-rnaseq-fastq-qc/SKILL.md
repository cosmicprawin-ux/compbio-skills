---
name: bulk-rnaseq-fastq-qc
description: "Audit paired-end bulk RNA-seq reads, interpret library-aware QC and decide whether a documented transformation is justified."
---

# Bulk RNA-seq FASTQ and library QC

Use when starting with raw FASTQ or reviewing preprocessing. Require sample/library/run/lane identity, read1/read2 declaration, single versus paired layout, protocol/strandedness evidence, file checksums and transformation history. A filename suffix alone is insufficient. Read pairs are fragments, not independent biological replicates.

1. Verify compressed integrity and parse complete four-line records, sequence/quality length equality and admissible character encoding. ASCII range checks alone cannot determine the quality offset; require producer/protocol evidence when Phred33/64 ranges overlap. Check mate identity and order, role evidence from /1,/2 or CASAVA headers, pair counts, and missing/surplus/orphan reads. The local strict parser rejects duplicate read identifiers so ambiguous run/lane concatenation must be resolved explicitly; this is a conservative intake rule, not a universal ban on duplicate sequences. Unmarked headers can establish matching identities but do not prove read roles.
2. Preserve original compressed bytes and hashes. Run read QC on originals. RNA-seq expression can make duplication biologically expected; raw FASTQ alone cannot classify all PCR duplicates [fastqc-duplication]. Never deduplicate or trim solely to silence a warning.
If evidence warrants trimming/cleanup, record tool/version/options and adapter source, write new derived files, retain paired mates consistently and report retention/orphan policy; rerun QC and link to originals. Keep kit/protocol declarations, auto-selected library type and observed orientation separate and resolve disagreements before production quantification. Confirm producer quality encoding instead of trusting a guessed offset or constant-quality string. Simulated error-free reads cannot establish sensitivity to real adapters, degradation or contamination.

Evidence and source locators: [public source metadata](../../../../citations/by-skill/bulk-rnaseq-fastq-qc.md).

Return original/derived read lineage, mate-role evidence, retained QC flags and unresolved producer/strandedness facts. The constant-I modeled example keeps its ambiguous quality encoding and actual FastQC quality FAIL; deduplication, trimming or reinterpretation of protocol is not justified by a cleaner report.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-fastq-qc.md)
