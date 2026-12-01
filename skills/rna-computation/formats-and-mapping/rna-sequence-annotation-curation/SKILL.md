---
name: rna-sequence-annotation-curation
description: "Curate RNA FASTA/GenBank sequence and transcript annotations with explicit alphabets, modified-base metadata, numbering and genome/transcript distinctions."
---

# RNA representations and file integrity

Use for RNA sequence records and their annotation. File extension and an A/C/G-only sequence cannot establish molecule type.

FASTA carries identifiers and sequence but does not preserve all annotated modifications, quality scores, isoforms or residue numbering. GenBank can carry sequence features and molecule metadata. Keep accession/version, organism/source, transcript/gene identity, strand, coordinate system and processing state together.

Require explicit RNA versus DNA input policy. An explicitly declared DNA→RNA transcription policy may replace T with U. Reverse complements, strand extraction, splicing and translation require their own stated biological context; not every RNA is protein coding.

Represent chemical modifications separately from canonical parent bases. Do not guess a modified residue from its first character, drop it as a ligand or imply an ordinary four-letter FASTA retains its chemistry. Preserve original residue identity plus authoritative parent mapping, position, author numbering and insertion code when relevant. SMILES describes chemical graphs and can represent nucleosides/modified chemistry; it is not a replacement for RNA sequence annotations or expression matrices.

Keep RNA database identifiers, transcript versions and genome-build/exon annotations linked. Do not silently collapse isoforms, strip version suffixes or treat genomic, transcript and structure-residue coordinates as interchangeable.

Read [public source metadata](../../../../citations/by-skill/rna-sequence-annotation-curation.md) and the [portable execution skill](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/rna-computation/execute-rna-foundation-formats/SKILL.md) when running the method.

## Practical result and retained limits

Return source and canonical sequences, explicit molecule/strand/coordinate conventions, authoritative modified-residue parent mappings and annotation-preservation checks. Verify feature identity and sequence/annotation roundtrip without treating a structure record as folding/expression analysis. T-to-U conversion is not implicit; document coding-oriented DNA/transcription policy when requested.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rna-sequence-annotation-curation.md)
