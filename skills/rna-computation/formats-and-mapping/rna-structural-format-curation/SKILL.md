---
name: rna-structural-format-curation
description: "Curate RNA PDB/mmCIF coordinates and dot-bracket/CT/BPSEQ secondary-structure representations while preserving modifications, identity and pseudoknot limits."
---

# RNA representations and file integrity

Use for RNA structural records and representation conversion. PDB/mmCIF can contain RNA, DNA, proteins, small molecules, ions and water. Determine polymer/entity type and chain identities from metadata; do not assume every chain is protein or infer RNA sequence from CA atoms.

Preserve polymer membership, modified nucleotides, author versus label residue/chain IDs, insertion codes, alternate locations, occupancy, model identity and missing residues. HETATM can be a genuine modified RNA polymer residue. Removing all HETATM records would discard323 polymer atoms in the public1EHZ example. Ions/waters and modified RNA must be classified using entity/residue evidence.

Prefer mmCIF when metadata and identifier capacity matter. A coordinate-only rewrite can lose canonical/polymer/modification categories even when atoms look unchanged. Keep residue maps with canonical sequence and original chemical identities.

Dot-bracket, CT and BPSEQ represent pairing/secondary structure, not3D coordinates or expression. Require sequence-length alignment, contiguous declared indices, partner bounds, no self-pairs and reciprocal pairing. CT has previous/next/partner and natural-numbering columns; zero denotes no partner. Preserve natural numbering and energy metadata where present.

The bounded local helper supports a linear single-chain CT profile with default natural numbering and canonical RNA IUPAC sequence. Other numbering profiles require a mapping-preserving reader. Its parentheses-only dot-bracket output refuses crossing pseudoknots or extended notation rather than deleting pairs; BPSEQ can retain an explicit reciprocal crossing pair table. This profile is narrower than every legal CT/WUSS/dot-bracket dialect.

A separate9nt controlled hairpin roundtrips parentheses/CT/BPSEQ for format mechanics only. Its pair table is not inferred from1EHZ and no free energy is claimed.

Do not equate canonicalizing modified bases with validating their force-field parameters, predicting an RNA fold or preparing an RNA complex for simulation. RNA language-model embeddings, thermodynamic secondary folding and3D/complex prediction require different inputs, methods and evidence.

Read [public source metadata](../../../../citations/by-skill/rna-structural-format-curation.md) and the [portable execution skill](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/rna-computation/execute-rna-foundation-formats/SKILL.md) when running the method.

Return the coordinate/category-preserving RNA export or the requested sequence/pair table with retained identifiers and explicit supported dialect. Crossing pairs may remain in reciprocal BPSEQ even when the bounded parentheses-only writer refuses them.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rna-structural-format-curation.md)
