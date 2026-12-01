---
name: protenix-prediction-workflow
description: "Select a Protenix release and prepare compatible JSON, alignment, template and output review without confusing code availability with parameter access."
---

# Protenix versioned complex prediction

Protenix JSON schema, selected named checkpoint, chemical components, optional protein/RNA alignments and templates supported by that release.

1. Resolve the named model before preparing features; v0.5, v1 and v2 do not have identical supported inputs or parameter terms.
2. Validate constructs, copies, ligand/ion identifiers, bonds and the documented JSON schema; record whether MSAs/templates are supplied or computed.
3. Use the release-specific pred CLI and compatible runtime; keep data preprocessing and outputs isolated.
4. Inspect component identity, sample/seed ranking, structural plausibility and confidence according to the selected model documentation.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/protenix-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

The pinned public README explicitly restricts Protenix-v2 weight redistribution. This collection contains public documents, not v2 weights or an accepted license. No Protenix execution is established here.

## Additional decision checks

- For operational depth of documented predictors, read [public source metadata](../../../../citations/by-skill/protenix-prediction-workflow.md). Distinguish installed/importable assets, successful model load, native forward, export/readback and default-quality inference.

For the pinned JSON, preserve the top-level list, entity copies and explicit IDs. Covalent entity/copy/residue positions are one-based, while numeric atom indices for SMILES/FILE ligands start at zero. The schema can accept polymer–polymer links that the model does not reliably realize; the documented cyclic-peptide head-to-tail and cysteine disulfide exceptions do not qualify arbitrary crosslinks. Contact/pocket constraints are soft guidance and need an output geometry check.

Return the selected release/checkpoint, reviewed schema/features and seed/sample confidence mapping. The documented v1 default 2021-09-30 and applied 2025-06-30 training cutoffs belong to different named checkpoints; retain the corresponding records rather than collapsing them into one date.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protenix-prediction-workflow.md)
