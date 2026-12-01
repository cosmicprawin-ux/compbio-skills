---
name: openfold-prediction-workflow
description: "Prepare original OpenFold inference with its supported checkpoints, feature pipeline and model configuration."
---

# Original OpenFold AF2-compatible workflow

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

FASTA or compatible processed features/alignments, OpenFold model preset/configuration, template database and selected weight format.

1. Choose an OpenFold-compatible checkpoint and config, documenting any converted parameter provenance.
2. Verify feature and alignment schemas, residue indexes, template dates and chain assumptions.
3. Use the release-specific inference entrypoint and preserve feature cache compatibility and runtime versions.
4. Review structure outputs and confidence with exact model/sample identities and any optional relaxation kept separate.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/openfold-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

AF2-like architecture does not make every OpenFold release/checkpoint binary compatible. No OpenFold model inference was executed in this wave.

## Additional decision checks

- For operational depth of documented predictors, read [public source metadata](../../../../citations/by-skill/openfold-prediction-workflow.md). Distinguish installed/importable assets, successful model load, native forward, export/readback and default-quality inference.

These checks preserve the original native/evidence scope.

## Practical contract and result

Choose monomer, AlphaFold-Multimer or Soloseq mode explicitly. The pinned multimer guide uses AlphaFold-Multimer v2.3 weights with model_1_multimer_v3 and matched PDB SeqRes/mmCIF snapshots; it states that only AlphaFold weights are available for this multimer mode. Multiple sequences passed through an older monomer AlphaFold-Gap route do not establish equivalent multimer inference.

Original OpenFold is a trainable PyTorch AF2 reproduction, separate from the OpenFold3 complex-prediction line. Match native or supported converted AF2 parameters to the exact config and feature schema; record conversion provenance instead of inferring compatibility from architecture. Return processed-feature/MSA/template identities and date policy, checkpoint/config, predicted and optional relaxed structures with corresponding confidence and sample IDs. Source-backed planning/input review is valid without claiming a native forward.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/openfold-prediction-workflow.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/openfold-prediction-workflow.md)
