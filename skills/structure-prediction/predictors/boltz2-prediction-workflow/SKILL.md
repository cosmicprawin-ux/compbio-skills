---
name: boltz2-prediction-workflow
description: "Run Boltz-2 prediction with explicit entities, MSA mode and checkpoint, keeping structure confidence separate from affinity outputs."
---

# Boltz-2 structure and affinity workflows

Versioned YAML with protein chains, ligands/ions, CCD/SMILES definitions, supplied alignments and supported template/constraint settings.

1. Record each entity ID, multiplicity and chemical identity, including ions shared between apo/holo inputs.
2. Select structure-only versus affinity prediction explicitly; record confidence and affinity checkpoint hashes and inference settings.
3. Resolve compatible checkpoint/runtime capabilities and stage alignment features separately from inference; platform kernel/temp settings are recorded in the execution context.
4. Read the model-index-matched mmCIF, confidence JSON and requested PAE/PDE arrays; retain case-level affinity output separately from per-sample structural scores.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/boltz2-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

Earlier native Boltz-2 inference and fresh archived apo/holo structure/confidence readback. No new Boltz inference.

Do not equate predicted affinity or a confidence score with experimental binding free energy. Check the exact target definition and units of the selected affinity head.

Return model-index-matched structure/confidence/PAE/PDE artifacts and the separate case-level affinity output when requested. An affinity head's endpoint and units must be read from that named release; per-sample structural confidence is not an interchangeable affinity estimate.

## Release-sensitive decision checks

Preserve the two affinity heads separately. In the pinned prediction guide, affinity_pred_value is log10(IC50 in micromolar), with smaller values denoting stronger predicted activity among active compounds; pIC50=6−value is dimensionless. affinity_probability_binary addresses binder/decoy classification under different supervision. Neither field is an experimentally measured affinity or a calibrated binding free energy, and a unit conversion cannot supply that calibration. The documented affinity interface is protein–small-molecule specific; unsupported target chemistry or a successful run alone does not validate extrapolation. Keep the actual structure/affinity checkpoints, task, molecular-weight correction and sample budget with the output.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/boltz2-prediction-workflow.md)
