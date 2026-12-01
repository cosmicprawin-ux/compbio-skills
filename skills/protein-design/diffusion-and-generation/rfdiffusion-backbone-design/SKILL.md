---
name: rfdiffusion-backbone-design
description: "Prepare RFdiffusion backbone design with validated contigs, motif/target maps and separate sequence-design and refolding handoffs."
---

# RFdiffusion backbone and motif mapping

Input backbone when conditioned, Hydra contig specification, checkpoint, length ranges, fixed motif/target residues, symmetry/hotspot settings and seeds.

1. Choose unconditional generation, motif scaffolding, binder design or partial diffusion and the matching checkpoint/config.
2. Resolve PDB chains/author residues before composing contigs. Fixed author-residue references and zero-based provide_seq positions use different coordinate systems.
3. Check native contig maps, output offsets and fixed sequence/structure masks before inference; quote Hydra lists as a single shell argument.
4. Generate into an isolated prefix; preserve resolved config, PDB and .trb mappings. Pass backbones to a separate sequence designer and then an appropriate refolding/geometry check.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/rfdiffusion-backbone-design.md) for architecture, release differences, examples and the tested boundary.

A10–14 identities and output maps were verified and motif geometry preserved. Generated glycine residues require sequence design/refolding. PDB B factors are fixed/diffused flags, not pLDDT; read native per-step confidence from TRB. Specialized checkpoints, binder design, symmetry and partial diffusion remain untested.

## Additional decision checks

- For complete backbone-to-sequence-to-refold handoff, read [public source metadata](../../../../citations/by-skill/rfdiffusion-backbone-design.md). Bind generated backbone, fixed motif map, sequence proposals and refolding inputs with immutable design IDs.

Return design PDB/TRB, resolved conditioning and fixed author-residue→output maps before sequence handoff. Preserve original successful generation and failed report serialization as separate events: the motif report was repaired by CPU readback without repeating denoising. PDB B factors remain fixed/diffused flags; native confidence is in TRB.

## Release-sensitive decision checks

RFdiffusion3 in RosettaCommons Foundry is an optional all-atom constrained-design route available before this review cutoff; it uses its own model registry, input schema, atom mappings and conditioning. Compare suitability for the requested motif/ligand task before selecting it. Preserve the earlier RFdiffusion 1/2 protocol and checkpoint for reproducibility and its established task; RFD3 is not a drop-in set of Hydra flags, nor evidence that an old valid design is obsolete. Bind the resolved checkpoint rather than a moving latest alias, and retain separate sequence-design/refolding/functional-evidence checks.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rfdiffusion-backbone-design.md)
