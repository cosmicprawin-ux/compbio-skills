---
name: backbone-sequence-design-handoff
description: "Carry backbone, fixed-site and chemical identities through diffusion design, sequence design and independent refolding review."
---

# Backbone-to-sequence-to-refolding handoff

Backbone coordinates and residue maps, fixed motifs/targets, ligand identity, generated FASTA and prediction/validation settings.

1. Create one immutable design ID binding the backbone, chemical context, motif map and generator settings.
2. Translate fixed motif positions into the sequence designer input map and verify all fixed residues/atoms after sequence export.
3. Build a predictor input from the actual designed sequence and intended oligomer/ligand state; record supplied templates and any generator-derived structure conditioning.
4. Compare mapped common backbone and motif atoms in a declared fit frame; preserve predictor confidence and clash/chemistry checks as separate metrics.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/backbone-sequence-design-handoff.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Self-consistent refolding does not prove expression, binding or function. A copied backbone used as predictor template is a conditioning choice, not an independent recovery test.

## Additional decision checks

- For complete backbone-to-sequence-to-refold handoff, read [public source metadata](../../../../citations/by-skill/backbone-sequence-design-handoff.md). Bind generated backbone, fixed motif map, sequence proposals and refolding inputs with immutable design IDs.
- For design selection and diversity assessment, read [public source metadata](../../../../citations/by-skill/backbone-sequence-design-handoff.md). Separate fixed-constraint satisfaction, geometry, sequence diversity, self-consistency and developability in selection.

Return a joined design/backbone/sequence/prediction record with immutable IDs and stage-specific maps. Keep fixed-constraint satisfaction, geometry, sequence diversity, self-consistency and developability as separate selection criteria; declare criteria before outcome selection and retain rejected candidates. The prior native handoff generated two 15-residue ProteinMPNN sequences preserving positions 6–10 GKTIT on an RFdiffusion scaffold; it did not test refolding or function.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/backbone-sequence-design-handoff.md)
