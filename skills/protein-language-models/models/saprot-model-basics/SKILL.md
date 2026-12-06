---
name: saprot-model-basics
description: "Use SaProt with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use SaProt with its checkpoint contract

ESM-like bidirectional masked model with joint amino-acid and Foldseek 3Di structure vocabulary. The original model paper uses approximately 40M AlphaFold2 structures. Later PDB, AFDB and larger corpus variants carry their own checkpoint identifiers and training histories. [Primary documentation](https://github.com/westlake-repl/SaProt).

1. Generate or obtain a mapped structural alphabet with chain and confidence provenance.
2. Verify one AA/structure pair per residue and preserve unknown-structure markers.
3. Use the correct marginalization over structure tokens for any amino-acid score and avoid supplying a mutant-dependent structure unless that is the intended experiment.

## Model details

Read [the checkpoint reference](../../../../references/guide-8e25272d4f43e3d7.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Unknown-structure markers are not measured structure. Distinguish pretraining/task checkpoints, actual 3Di extraction, requested encoder outputs and any claimed structural benefit. Batch/single consistency is a separate check, not biological validation.

A native AA# export verifies unknown-structure mode mechanics; it does not demonstrate useful structure conditioning. The inspected guidance distinguishes 35M/650M frozen-embedding SA-input requirements from later 1.3B AA-only behavior. Check the exact checkpoint manual before treating unknown-structure features as appropriate for a downstream biological claim.

Return AA/3Di pairing/missingness and any amino-acid marginalization convention with outputs.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/saprot-model-basics.md)
