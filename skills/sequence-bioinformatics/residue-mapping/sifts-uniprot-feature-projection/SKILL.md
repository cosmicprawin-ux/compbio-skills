---
name: sifts-uniprot-feature-projection
description: "Map UniProt annotations onto an experimental PDB chain with residue-level SIFTS, explicit numbering namespaces, and coordinate coverage."
---

# Project UniProt features onto a PDB chain

1. Bind the coordinate file and SIFTS release to the same PDB entry and the intended author and label chains. Pin the UniProt accession or isoform and the entry and sequence versions.
2. Join residue mappings through the mmCIF polymer scheme and atom-site identities. Verify sequence identity and preserve label sequence positions, author residue IDs, insertion codes, modifications and sequence variants separately. Reconcile any mismatch explicitly.
3. Treat residues missing from the model as sequence-mapped with absent coordinate IDs. Preserve their interval mapping and the official observation flag. Cross-check observed positions against the coordinate model.
4. Project only features with understood coordinate semantics. Retain evidence and record mappings to multiple sites, gaps or absent residues. An annotated binding or modification site identifies a sequence location. Use deposited chemistry and observed geometry to assess its state in the selected structure.

[PDBe SIFTS residue data](https://www.ebi.ac.uk/pdbe/docs/sifts/quick.html), [SIFTS methodology](https://pmc.ncbi.nlm.nih.gov/articles/PMC13174438/)

## Additional decision checks

- For construct/isoform/tag-aware mapping, read [public source metadata](../../../../citations/by-skill/sifts-uniprot-feature-projection.md). Build an explicit construct-to-canonical-to-coordinate map for each isoform, tag, fusion and mutation.

Preserve the worked 1HCK distinction: 298 mapped sequence positions, 294 observed residues and positions 37–40 mapped without coordinates. The Thr160 phosphorylation annotation maps to deposited THR; report the reference feature and observed component separately rather than labeling the coordinate phosphorylated.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/sifts-uniprot-feature-projection.md)
