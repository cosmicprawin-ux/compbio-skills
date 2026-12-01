---
name: rnaseq-experimental-read-quantification
description: "Audit real RNA-seq FASTQ mates and compatible transcript/genome annotation, run scoped quantification and preserve estimated-count handoffs."
---

# Experimental RNA-seq read quantification

Use for raw bulk RNA-seq reads through transcript quantification and an audited gene-estimate export.

Require accession/sample/library identity, organism/build/annotation, paired-read roles, quality encoding, strandedness evidence, transcript IDs and the intended count representation. A filename, lane or read count does not establish biological replication. Do not apply bulk trimming/counting to single-cell barcode/UMI read segments without an explicit chemistry contract.

Validate complete mate pairing and unique fragment identities, lengths/alphabet, quality-length coherence and declared encoding. Overlapping ASCII ranges cannot uniquely infer historical FASTQ encoding. Review FastQC flags in assay context; do not edit qualities to obtain PASS.

Check contigs, coordinate bounds, transcript identifiers, exon/strand consistency and complete unique transcript-to-gene coverage. Reject a full annotation containing unknown contigs for alignment. Do not silently strip extra transcripts or guess gene mappings. If using a narrower valid exon-derived map for a transcript-quantification task, declare the selected feature types and exact matched reference; retain the rejected full annotation.

Use a freshly built version-matched index, explicit mapping/bias/decoy settings and library inference or a supported known orientation. Preserve native library-format evidence and unresolved orientation warnings. A transcript-only index, a decoy-aware index and genome alignment/counting are distinct approaches.

Keep Salmon NumReads as fractional estimated allocations. Retain transcript TPM/length/effective length, complete quantification metadata, tx2gene coverage and raw files. Sum estimated counts only as an audited export; it is not native tximport/tximeta, length-aware DE import or measured integer counts. Do not run DE from one biological sample.

Native chemistry-aware single-cell UMI correction/counting, raw empty-droplet calling, a full nf-core run, STAR/featureCounts and production-scale multi-sample validation remain separate readiness tasks.

Read [public source metadata](../../../../citations/by-skill/rnaseq-experimental-read-quantification.md) and the [portable execution skill](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/transcriptomics/execute-rnaseq-real-read-quantification/SKILL.md) when running the method.

## Actual QC and library limits

## Practical result and retained limits

Bind the actual read selection/preprocessing, assay layout, reference/index/decoy, annotation features and bias settings. Reject unknown-contig or mismatched transcript/feature maps for the affected use; a valid exon-derived map does not validate ignored feature types. Keep auto-selected library type, observed orientation and explicit strand-sensitivity settings separate; resolve protocol before production use. Preserve raw sources and unsupported inputs. A quantification/format handoff neither needs nor qualifies one-sample differential expression, trimming or deduplication.

## Quantifier migration boundary

Retain the qualified Salmon1.10.3 outputs as their own immutable versioned cohort. For an intentional2.x migration, build a new compatible index and pin mapping, pairing, bias and inferential-replicate settings. Salmon2.12.0 (2026-11-19) removes --online, changes small-dovetail pairing and fixes --posBias effective lengths, so equal inputs/seeds do not promise identical transcript allocations. Compare keyed NumReads/effective lengths and downstream length handling before combining results across versions. [Official release notes](https://github.com/COMBINE-lab/salmon/releases/tag/v2.12.0).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rnaseq-experimental-read-quantification.md)
