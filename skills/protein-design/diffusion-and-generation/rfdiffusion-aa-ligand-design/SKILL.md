---
name: rfdiffusion-aa-ligand-design
description: "Prepare RFdiffusionAA ligand/motif-conditioned backbone generation and preserve chemical atoms through sequence design."
---

# RFdiffusion All-Atom ligand-conditioned design

Mapped input PDB ligand residue/atoms, selected protein motif, contig/length settings, checkpoint/container, diffusion steps and design seeds.

1. Verify ligand residue identity, chemical graph, coordinates and any fixed catalytic/binding motif in the input frame.
2. Select ligand-only versus ligand-plus-protein-motif design and validate contig/motif mappings for this implementation.
3. Use the documented isolated container/runtime and preserve deterministic seed/design_startnum and resolved inference settings.
4. Keep ligand and fixed atoms through LigandMPNN or another suitable sequence-design stage, then assess refolding, motif geometry and chemical contacts.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/rfdiffusion-aa-ligand-design.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

The README explicitly says generated sequence identities outside the supplied motif are not meaningful. Do not use them directly as designed FASTA. No RFdiffusionAA model was executed.

## Additional decision checks

- For ligand/atom-conditioned design modes, read [public source metadata](../../../../citations/by-skill/rfdiffusion-aa-ligand-design.md). Match ligand/atom-conditioned design mode to its released checkpoint and supported chemical selectors.

Return generated backbone plus ligand/fixed-atom/motif identity maps and a separate sequence-design input. Generated nonmotif residue identities are placeholders rather than ready designed FASTA.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rfdiffusion-aa-ligand-design.md)
