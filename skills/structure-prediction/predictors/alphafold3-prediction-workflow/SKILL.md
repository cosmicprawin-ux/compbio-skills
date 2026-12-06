---
name: alphafold3-prediction-workflow
description: "Prepare and run a versioned AlphaFold3 biomolecular prediction and review same-sample structures, chemistry and confidence."
---

# AlphaFold3 Biomolecular Complex Prediction

Prepare versioned AlphaFold3 JSON inputs, separate CPU MSA/template staging from GPU inference, and audit same-sample mmCIF structures alongside their matched confidence sidecars.

## Decision Procedure & Commands

1. **Pin code release, parameter variant, and JSON dialect:** Record the AF3 code version (`v3.0.3+` Apache 2.0; `v3.0.5` fixes input/chain-order, CCD-cache, and confidence chain-ID handling) separately from the parameter variant (original, SynthID-watermarked, or leaving-atom fine-tuned—never substitute silently). Declare exact protein/nucleic chains, copies, CCD/user ligands, ions, covalent bonds, and seeds.
2. **Stage CPU data pipeline separately from GPU inference** (prevents GPU idle timeout during MSA/template search; distinguish omitted MSA fields from intentionally empty `""` fields—an empty-MSA smoke test is NOT the accuracy protocol):

```bash
# Step 1 (CPU job): MSA and template search -> writes *_data.json
python run_alphafold.py --json_path=input.json --output_dir=af3_out \
  --model_dir=$AF3_WEIGHTS --db_dir=$AF3_DBS --run_data_pipeline=true --run_inference=false
# Step 2 (GPU job): diffusion inference on processed *_data.json
python run_alphafold.py --json_path=af3_out/job/job_data.json --output_dir=af3_out \
  --model_dir=$AF3_WEIGHTS --run_data_pipeline=false --run_inference=true
```

3. **Pair each seed/sample mmCIF with its exact confidence JSONs** (`summary_confidences.json` and `confidences.json`) and check axis conventions ([official AF3 output docs](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)):

```python
import json, numpy as np
summary = json.load(open("seed-1_sample-0/summary_confidences.json"))
full = json.load(open("seed-1_sample-0/confidences.json"))
# atom_plddts has ATOM axis; pae is [token_i, token_j] = error of token j when aligned on token i
pae = np.asarray(full["pae"])
print("ranking_score:", summary["ranking_score"], "ipTM:", summary["iptm"], "pTM:", summary["ptm"], "clash:", summary["has_clash"])
```

## Sanity Ranges & Worked Checks

| Metric / Field | Typical Interpretation Band | Caution / Convention |
| --- | --- | --- |
| `atom_plddts` (`0–100`) | `>90` very high; `70–90` confident; `<50` disordered/low | **Atom-indexed** (not residue-indexed); verify against mmCIF atoms |
| `pae[i, j]` (`Å`) | `<5 Å` strong relative placement; `>15 Å` uncertain | **Asymmetric**: error on token `j` aligned on token `i` (transposing changes question) |
| `ptm` / `iptm` (`0–1`) | `iptm > 0.8` high interface confidence; `< 0.6` low | Does NOT prove experimental binding affinity (`Kd`/`ΔG`) or dynamics |
| `ranking_score` | `0.8*iptm + 0.2*ptm + 0.5*fraction_disordered - 100*has_clash` | Orders samples within ONE run; NOT calibrated accuracy or affinity |
| `has_clash` | `0.0` expected | `1.0` flags severe steric clash; inspect geometry before downstream MD |

## Stop / Reject Conditions

- **Reject** pairing coordinates from one seed/sample (e.g., `model.cif`) with confidence JSON from another sample or seed.
- **Reject** claiming an apo/holo conformational shift from AF3 alone (AF3 can predict holo-like states without ligand, and multiple seeds do not approximate a Boltzmann ensemble).
- **Stop** if `unpairedMsa=""` / `templates=[]` was used for a smoke test—never report empty-alignment output as standard AF3 accuracy.

## Acceptance Output

Return AF3 code version and parameter variant, database cutoff/lineage, processed `*_data.json` digest, per-seed/sample `(mmCIF, summary_confidences, confidences)` pairing, `ranking_score`/`ptm`/`iptm`/`has_clash`, chain/ligand stoichiometry check, and explicit limits (confidence != affinity).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/alphafold3-prediction-workflow.md)
