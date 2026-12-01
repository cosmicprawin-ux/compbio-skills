---
name: alphafold2-prediction-workflow
description: "Prepare AlphaFold2 monomer or Multimer inference with matched MSA/templates, preset, model parameters and output review."
---

# AlphaFold2 and Multimer prediction

FASTA sequences/chains, database preset, monomer/PTM/Multimer model preset, template date cutoff and seed/recycle settings.

1. Choose monomer versus Multimer and preserve exact constructs and chain-copy ordering.
2. Prepare MSAs/templates with compatible databases and a declared maximum template date; retain paired/unpaired alignment provenance for complexes.
3. Run the matching native parameter/preset combination and retain unrelaxed structures, processed features, metrics and optional relaxation separately.
4. Match model IDs and rankings to pLDDT/PAE/pTM/ipTM where supported. Interpret ranking criteria according to the selected preset.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/alphafold2-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Relaxation changes coordinates but does not create independent predictions. AF3 inputs and weights are not drop-in substitutes. Installation/import evidence alone is not end-to-end validation.

## Additional decision checks

- For operational depth of documented predictors, read [public source metadata](../../../../citations/by-skill/alphafold2-prediction-workflow.md). Distinguish installed/importable assets, successful model load, native forward, export/readback and default-quality inference.

Return the exact monomer/PTM/Multimer preset, chain-copy order, feature/MSA/template identities and unrelaxed/relaxed artifact distinction. Source-backed operational guidance is usable for planning or archive review; it does not certify a current native runtime or every parameter preset.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/alphafold2-prediction-workflow.md)
