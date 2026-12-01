---
name: rna-omics-file-interoperability
description: "Validate RNA-seq FASTQ, GTF/GFF/BED, SAM/BAM and sparse matrix/H5AD relationships without losing coordinate, identifier or count-state semantics."
---

# RNA representations and file integrity

Use when converting or joining sequencing files, annotation, alignments and expression matrices. These represent different objects; conversion must preserve both values and meaning.

FASTA is sequence; FASTQ is reads plus quality; GTF/GFF models genomic features; BED usually uses0-based half-open intervals; SAM text POS is1-based while BAM/pysam reference starts use0-based coordinates. Preserve assembly/contig names, strand, gene/transcript IDs and reference hashes. For ordinary nonzero-length GTF/GFF closed spans, [start,end] becomes BED [start−1,end), with length conserved. GFF3 zero-length insertion features have separate point semantics: start=end denotes the site immediately to the right of that base, so retain the feature type and boundary (for example [start,start) in a zero-based point representation). Circular origin-spanning features also need an explicit contig-length/splitting policy. Do not apply the closed-span rule to already zero-based inputs.

Read CIGAR operations explicitly. Splice N consumes reference positions but not query bases; insertions, deletions, clipping and strand affect coordinate maps differently. A sequence aligned with5M10N5M spans20 reference positions with10 query bases, with10 reference positions skipped. A region fetch inside that splice gap may still return the spanning alignment; interval overlap does not imply nucleotide coverage. CB/UB tags carry barcode/UMI information; their presence is not proof of correct chemistry, UMI correction or cell calling. Sorting/indexing and reference dictionary compatibility are separate checks.

Matrix Market stores sparse numeric coordinates with1-based file indices, but it does not by itself specify gene/cell orientation, feature IDs, assay or count meaning. Match its axes to features and barcodes. Legacy10x matrices are often gene×cell; AnnData is cell×feature. Require an explicit transpose where appropriate, unique aligned IDs, dimensions and exact integer-count conservation for a raw-count export.

The public226gene×62cell toy exports to H5AD with18,209 exact counts and unchanged feature/barcode keys. The separate controlled spliced SAM/BAM roundtrip checks reference blocks, indexing and CB/UB tags. Neither validates raw single-cell counting or creates biological replicates.

Reject unknown reference contigs, incomplete/conflicting transcript-to-gene maps, ambiguous orientation, duplicate identities, invalid values or coordinates and unsupported count states. Preserve exclusions and original files. RNA read processing still needs a chemistry-aware native workflow before a real single-cell FASTQ-to-count claim.

Read [public source metadata](../../../../citations/by-skill/rna-omics-file-interoperability.md) and the [portable execution skill](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/rna-computation/execute-rna-foundation-formats/SKILL.md) when running the method.

Generic Matrix Market values can legally be negative, whereas a raw RNA count export imposes its own nonnegative integral contract. A spanning spliced alignment may be returned by interval fetch without covering bases inside its skipped intron.

## AnnData schema migration boundary

For an intentional AnnData0.13 migration, pin schema as well as package version.0.13.0 (2026-07-07) removes the constructor dtype argument and AnnData.concatenate, makes .X copy-on-write and includes .X as layers[None]; Zarr dependency/write defaults also change. Do not assume edits of a sliced .X propagate to the parent or that every layers key is a named biological count representation. Reopen exports and compare keyed counts, feature/cell axes and intended edits. This does not alter historical H5AD qualification. [Versioned release notes](https://github.com/scverse/anndata/blob/0.13.4/docs/release-notes/0.13.0.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rna-omics-file-interoperability.md)
