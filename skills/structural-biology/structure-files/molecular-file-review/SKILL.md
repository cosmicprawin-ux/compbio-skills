---
name: molecular-file-review
description: "Inspect, map, visualize or edit protein and ligand files, including FASTA, mmCIF, PDB and SDF, while keeping a verifiable record of changes."
---

# Molecular file review

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Identify whether the request is to inspect, convert, visualize, or make a scientific edit. Preserve the original file and record its accession or digest. Inspect formats with a parser suited to the format. For a fetched coordinate file, record the source, model, and assembly or asymmetric unit.
2. For protein mapping, resolve the polymer entity and chain. Keep author numbering and chain labels alongside canonical labels, insertion codes, and model number. Compare deposited sequence, reference FASTA or UniProt sequence, and residues actually observed in coordinates. State which sequence a result describes. Flag alternate conformers and unresolved residues before editing.
3. For ligands, stage the authoritative chemical graph from SDF or vetted SMILES alongside coordinates. Confirm bond orders, formal charge, stereochemistry and atom mapping before selecting a tautomer, protonation state, or conformer. Distinguish a defined chemical change from a file-format conversion. Record which features the target format represents.
4. In PyMOL or a structure viewer, select the exact chain, ligand, or mapped residues before orienting or aligning. Report atom selection, reference, and alignment scope with an RMSD. Visual inspection supports an interpretation alongside parser and geometry checks. Save edits as a new file, re-read it with the matching parser, and report what changed.

Use version-matched parser documentation for implementation details; an available Biopython skill can provide additional procedural guidance. [Biopython Tutorial](https://biopython.org/docs/latest/Tutorial/) · [wwPDB mmCIF guidance](https://mmcif.wwpdb.org/docs/faqs/pdbx-mmcif-faq-general.html) · [SIFTS](https://doi.org/10.1038/s41597-023-02101-6) · [RDKit](https://www.rdkit.org/docs/) · [PyMOL](https://pymol.org/)

## Execution and evidence

## Release-sensitive applicability review (2026-11-29)

Keep structure accessions and chemical-component IDs in separate namespaces. Accept the full extended PDB accession (pdb_ plus eight alphanumeric characters) and preserve its mapping to a historical four-character accession where one exists; do not trim prefixes or leading zeros. CCD identifiers can have five characters, so a three-character residue-name field or regex is not a general chemical-identity contract. Choose mmCIF for records whose identifiers or contents cannot be represented in legacy PDB; if a downstream tool needs PDB, make the lossy mapping explicit and reversible. Legacy PDB remains usable for representable historical records. Announced archive-transition dates are future plans, not evidence that a transition has already happened. This review adds no new parser/export qualification.

Sources: [official source 1](https://www.rcsb.org/news/feature/67edb35096cbbd16fc52edaf) · [official source 2](https://www.wwpdb.org/news/news?year=2024) · [official source 3](https://mmcif.rcsb.org/docs/faqs/pdbx-mmcif-faq-general.html) · [official source 4](https://www.rcsb.org/docs/general-help/identifiers-in-pdb)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/molecular-file-review.md)
