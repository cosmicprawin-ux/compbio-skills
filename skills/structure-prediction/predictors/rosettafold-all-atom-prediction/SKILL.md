---
name: rosettafold-all-atom-prediction
description: "Prepare RoseTTAFold All-Atom Hydra configurations for proteins, nucleic acids and small-molecule complexes with mapped chemical and chain identities."
---

# RoseTTAFold All-Atom prediction

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Hydra configuration with required chain-keyed protein_inputs, na_inputs, sm_inputs and supported covalent-bond declarations.

1. Review noncanonical chemistry, covalent bonds, stereochemistry and atom naming against the released input schema.
2. Resolve the Hydra configuration against chain-keyed FASTA/NA inputs and small-molecule input plus input_type. For covalent modification, use a stable SDF atom order: protein residue and ligand atom selectors are one-based, remove ligand leaving groups explicitly, and provide required new chirality. This release cannot declare bonds between two small-molecule chains; merge the intended chemical graph into one SDF when supported.
3. Use the pinned RFAA environment or documented container, with its own weights, alignments, templates and external-tool requirements; do not copy settings from RFdiffusion.
4. Review predicted coordinates and documented error estimates, matching residues and chemical components to the input.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/rosettafold-all-atom-prediction.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Not every modification/task shown in the paper is implemented identically in every release. SignalP or other dependencies can have separate terms.

## Practical contract and result

Return the resolved Hydra configuration, chain-keyed protein/NA/small-molecule inventory, supported covalent-bond declarations and atom/chemical identity maps, with exact release/checkpoint/alignment/template resources. Match exported components and documented error estimates to the input and native sample. RFAA prediction is distinct from Rosetta energy protocols and RFdiffusion design; neither their configuration nor native evidence substitutes for RFAA. Retain source-specific terms such as SignalP dependencies and release-dependent modification support.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/rosettafold-all-atom-prediction.md) records changes and actual inspected sources; the public citation page supplies source context.

## Release-sensitive decision checks

Foundry RF3 is an optional separate structure-prediction model available by the review cutoff. Keep RFAA as the reproducible older prediction route where its supported chemistry fits; RF3 has its own checkpoint, training provenance, input/atom semantics and terms. RFdiffusion3 is a design model, not a replacement name for either prediction model. A different model or release requires its own output/chemical-identity checks before results are compared.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rosettafold-all-atom-prediction.md)
