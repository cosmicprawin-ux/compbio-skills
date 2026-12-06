---
name: boltz2-prediction-workflow
description: "Run Boltz-2 prediction with explicit entities, MSA mode and checkpoint, keeping structure confidence separate from affinity outputs."
---

# Boltz-2 Structure and Affinity Workflows

Prepare versioned Boltz-2 YAML inputs, explicitly separate structure-only from protein–small-molecule affinity prediction, and audit model-index-matched mmCIF, confidence, and affinity outputs.

## Decision Procedure & Commands

1. **Freeze entity and chemistry definitions in YAML:** Record every protein/nucleic chain ID, multiplicity, ligand CCD or canonical SMILES, and ions (keep shared ions matched between apo/holo runs). Specify whether `properties: [affinity: {binder: <CHAIN>}]` is requested.
2. **Pin checkpoints, MSA mode, and sample budget explicitly:** Record structure and affinity checkpoint hashes, precomputed vs server MSA mode, recycling/sampling steps, and diffusion sample count. Stage MSA generation separately from GPU inference when running offline/on HPC.
3. **Run Boltz-2 and inspect matched structure + confidence + affinity outputs:**

```bash
boltz predict input.yaml --out_dir boltz_out --diffusion_samples 5 --recycling_steps 3 --seed 42
```

```python
import json, numpy as np
conf = json.load(open("boltz_out/predictions/job/confidence_job_model_0.json"))
pae = np.load("boltz_out/predictions/job/pae_job_model_0.npz")["pae"]
aff = json.load(open("boltz_out/predictions/job/affinity_job.json"))  # case-level, NOT per-model
# Keep the two affinity heads strictly separate:
pred_log10_ic50_uM = aff["affinity_pred_value"]     # smaller = stronger predicted activity
pIC50 = 6.0 - pred_log10_ic50_uM                    # dimensionless pIC50 = -log10(IC50 in M)
binder_prob = aff["affinity_probability_binary"]    # binder vs decoy classification probability
```

4. **Preserve strict head separation:** The Boltz-2 affinity interface is protein–small-molecule specific and emits two differently supervised heads—`affinity_pred_value` (continuous activity) and `affinity_probability_binary` (binder/decoy classifier). Neither is an experimentally measured `Kd` or calibrated `ΔG`.

## Sanity Ranges & Worked Checks

| Output Field | Definition & Units | Interpretation / Caution |
| --- | --- | --- |
| `affinity_pred_value` | `log10(IC50 in µM)` (e.g., `-1.0` -> `0.1 µM`, `0.0` -> `1 µM`, `+1.0` -> `10 µM`) | **Smaller = stronger**; convert `pIC50 = 6 - value` (e.g., `-1.0 -> pIC50 7.0`) |
| `affinity_probability_binary` | `[0, 1]` binder-vs-decoy classifier probability | Separate supervision from `affinity_pred_value`; do NOT convert to `ΔG` |
| `confidence_score` / `iptm` / `ptm` | `[0, 1]` per-model structural confidence | Per-sample (`model_0..k`); NOT interchangeable with case-level affinity |
| `pae` / `pde` arrays | Pairwise alignment / distance error (`Å`) | Verify exact `model_i` index matches `job_model_i.cif` |
| Affinity target scope | Protein + small-molecule ligand only | Unsupported chemistry (peptides/metals/covalent) invalidates affinity head |

## Stop / Reject Conditions

- **Reject** equating `affinity_pred_value` or `RT ln(IC50)` conversion with experimentally calibrated binding free energy `ΔG°`.
- **Reject** inverting the sign of `affinity_pred_value` (remember smaller/more negative `log10(IC50_µM)` = tighter predicted potency, whereas larger `pIC50 = 6 - value` = tighter).
- **Reject** mixing `model_0.cif` coordinates with `model_1` confidence/PAE arrays, or requesting affinity on unsupported non-small-molecule binders without documenting out-of-domain status.

## Acceptance Output

Return YAML input digest, Boltz-2 release and structure/affinity checkpoint hashes, MSA mode and sample budget, model-index-matched `(mmCIF, confidence, PAE/PDE)` table, separate case-level `(affinity_pred_value, pIC50, affinity_probability_binary)`, and explicit domain limits.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/boltz2-prediction-workflow.md)
