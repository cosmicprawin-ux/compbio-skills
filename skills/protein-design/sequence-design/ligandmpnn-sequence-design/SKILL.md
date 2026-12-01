---
name: ligandmpnn-sequence-design
description: "Design protein sequences with explicit LigandMPNN model selection, ligand context, fixed residues and output-sequence mapping."
---

# LigandMPNN sequence design

Protein backbone and retained ligand/ion context, explicit model_type/checkpoint, fixed/redesigned sites, chain selection, sampling temperature and seed.

1. Validate backbone atom conventions and the ligand/ion atoms that supply chemical context; map fixed sites using the parser supported by that release.
2. Set model_type=ligand_mpnn explicitly when ligand-aware conditioning is intended: the documented default is ProteinMPNN.
3. Pin the ligand-aware noise variant, temperature, seed and design count, preserving native/fixed chains and residue mapping.
4. Read FASTA/stats/backbone outputs together; verify length, fixed identities and any side-chain packing as a separate operation before refolding/geometry review.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/ligandmpnn-sequence-design.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Existing ProteinMPNN conditional scoring in this library does not validate LigandMPNN. Sequence likelihood/recovery is not binding or stability calibration. No native LigandMPNN run here.

## Additional decision checks

- For ligand/atom-conditioned design modes, read [public source metadata](../../../../citations/by-skill/ligandmpnn-sequence-design.md). Match ligand/atom-conditioned design mode to its released checkpoint and supported chemical selectors.

LigandMPNN selectors preserve deposited chain, residue number and insertion code (for example B82A), unlike the original ProteinMPNN parsed-chain offset convention. chains_to_design retains other input chains as fixed context, whereas parse_these_chains_only removes unselected chains from parsing/output. Keep ligand_mpnn_use_atom_context enabled when ligand conditioning is intended; the cutoff_for_score controls reported near-ligand confidence, not which atoms are supplied to the model.

Return actual FASTA/stats/backbone mappings with the selected model_type and ligand/ion context. Side-chain packing is a separate operation; preserving fixed sequence does not by itself validate packed chemistry or binding. A repository default of ProteinMPNN must not silently substitute for intended ligand_mpnn conditioning.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligandmpnn-sequence-design.md)
