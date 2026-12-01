---
name: rna-pairwise-alignment-coordinate-maps
description: "Align RNA sequences with explicit scoring, ambiguity and orientation/splicing coordinate maps while preserving source identities."
---

# RNA alignment and coordinate maps

Use for RNA pairwise alignment and explicit position maps. Determine whether the question concerns full-sequence correspondence, a local motif, orientation or genomic splicing before choosing a method. Homology gaps, genomic introns, missing structural residues and model padding are different objects.

Require molecule/alphabet, sequence source/version, orientation and position conventions. ACG-only strings do not identify molecule type. Preserve the original input and canonicalization policy. Explicit DNA→RNA transcription depends on coding/template strand; T→U alone does not resolve strand. Chemical modifications remain in the source annotation even when an algorithm uses parent bases.

Set scoring and mode explicitly. The qualified Biopython1.84 example uses global match2/mismatch−1/open−3/extend−1, including terminal gaps. A gap of lengthk costs open+(k−1)*extend. Do not rely on library defaults across versions or force this scoring on every biological task.

Inspect score, aligned symbols, native indices/coordinates and alternative optimal alignments. A high score is not homology significance or a mutation-effect measurement.

Export reference/query positions, alignment-column positions, orientation, gap/null entries and source keys. For a global full-sequence map, validate that every ungapped input residue appears exactly once and reconstructed symbols/score agree; use the mode-specific local-interval checks below for local alignments. Roundtrip the gapped FASTA and keep its coordinate/identity sidecar; FASTA alone loses that map.

For reverse orientation, align a declared reverse complement and explicitly transform oriented indices back to the original query. The controlled76nt reverse-complement example checks j→L−1−j and complementary symbols, not a new natural homolog.

For genomic transcripts, use compatible contig/build/exon/strand metadata. Order positive-strand exons ascending; order negative-strand blocks in transcript direction and reverse-complement their bases. Build an explicit transcript↔genome map; intronic positions have no transcript coordinate. One real positive- and one negative-strand yeast transcript are reconstructed from the prior matched public exon/reference illustrative case, separate from1EHZ. Do not infer1EHZ's locus from an unrelated reference.

The primary public RNA is a canonical76nt tRNA with14 source modification annotations kept separately. Its edited query and reverse complement are controlled cases; edited molecules have no measured modification pattern or functional label.

Read [public source metadata](../../../../citations/by-skill/rna-pairwise-alignment-coordinate-maps.md), [portable execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/rna-computation/execute-rna-alignment-coordinate-maps/SKILL.md) and the track results before reusing the method.

> Current classified reference edition. [Selected source](SKILL.md) · [public source metadata](../../../../citations/by-skill/rna-pairwise-alignment-coordinate-maps.md) · [public source metadata](../../../../citations/by-skill/rna-pairwise-alignment-coordinate-maps.md). Follow the source workflow’s documented environment and working directory.

## Bounded revision

Coordinate verification depends on mode. For global full-sequence export, account for every residue once; for a local alignment, account for every residue in each aligned interval once and retain the omitted flanks as explicitly unmapped source intervals. Do not pad local flanks into homology gaps or reject a valid local motif because the full input is absent. Gapped FASTA roundtrips only the represented aligned slice; full input identity needs the original sequence and interval sidecar.

Distinguish per-residue indices from interval boundaries. PairwiseAligner coordinates describe blocks with Python slice semantics. For an explicitly reverse-complemented query of lengthL, oriented residue j maps to L−1−j (zero-based); an oriented half-open interval [a,b) maps to [L−b,L−a) in the original query. Preserve interval length and the reversed residue order; interval boundaries use a different formula from residue indices.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rna-pairwise-alignment-coordinate-maps.md)
