---
name: protein-mutation-ddg-curation-and-evaluation
description: "Curate protein folding and binding mutation ΔΔG datasets and audit predictor benchmarks with explicit sign conventions, antisymmetry checks and homology-clustered splits."
---

# Protein Mutation ΔΔG Curation and Evaluation

Curate experimental mutation stability (`ΔΔG_fold`) or binding (`ΔΔG_bind`) datasets and evaluate predictors with explicit sign conventions, thermodynamic antisymmetry tests, and leakage-free homology splits.

## Decision Procedure & Commands

1. **Freeze the sign convention and physical endpoint explicitly:** Never merge datasets without verifying sign direction (`kcal/mol` vs `kJ/mol`, `ΔΔG_fold` vs `ΔΔG_bind` vs `ΔTm`). Standard biophysics convention: `ΔΔG = ΔG_mut - ΔG_wt` (positive = destabilizing for folding/binding), whereas some stability databases (e.g., ProTherm/FireProtDB exports) invert the sign (`ΔΔG = ΔG_wt - ΔG_mut`, negative = destabilizing). Record exact sign and conditions (`pH`, `T`, buffer, assay).
2. **Prevent sequence-homology and position leakage in splits:** Random mutation-level splits leak homologous proteins and identical wild-type scaffolds between train and test, inflating `r` dramatically. Cluster wild-type proteins by sequence identity (e.g., `MMseqs2` at `25–30%` sequence identity, `>=80%` coverage) before assigning train/val/test folds.
3. **Evaluate direct + reverse antisymmetry (`ΔΔG(A -> B) == -ΔΔG(B -> A)`) and metrics cleanly:**

```python
import numpy as np
from scipy.stats import pearsonr, spearmanr

def eval_ddg(y_true, y_pred_dir, y_pred_rev=None):
    yt, yd = np.asarray(y_true, float), np.asarray(y_pred_dir, float)
    out = {
        "n": len(yt),
        "pearson_r": float(pearsonr(yt, yd)[0]),
        "spearman_rho": float(spearmanr(yt, yd)[0]),
        "rmse_kcal": float(np.sqrt(np.mean((yd - yt) ** 2))),
        "mae_kcal": float(np.mean(np.abs(yd - yt))),
    }
    if y_pred_rev is not None:
        yr = np.asarray(y_pred_rev, float)
        out["antisym_r_dir_rev"] = float(pearsonr(yd, yr)[0])     # ideal: -1.00
        out["antisym_bias_delta"] = float(np.mean(yd + yr))       # ideal:  0.00 kcal/mol
    return out
```

4. **Deduplicate and audit multi-assay conflicts:** Group repeated measurements by `(UniProt/PDB, chain, pos, wt, mut, pH, T)` and inspect replicate spread (experimental `ΔΔG` reproducibility floor is typically `~0.4–0.6 kcal/mol`); never treat experimental noise as predictor error.

## Sanity Ranges & Worked Checks

| Benchmark Check | Expected / Target Behavior | Leakage / Failure Red Flag |
| --- | --- | --- |
| Sign convention | Explicit formula (`ΔG_mut - ΔG_wt` vs `ΔG_wt - ΔG_mut`) | Mixing conventions flips correlation sign silently |
| Unit check | `kcal/mol` (`1 kcal/mol = 4.184 kJ/mol`) | Pooling `kJ/mol` and `kcal/mol` inflates RMSE ~4x |
| Antisymmetry (`r_d-r`, `<δ>`) | `r(dir, rev) ≈ -1.0`, `mean(dir + rev) ≈ 0.0 kcal/mol` | Unsymmetrized ML predictors often show `r_d-r > -0.3` and destabilizing bias |
| Homology split threshold | `<= 25–30%` sequence identity across train/test clusters | Random mutation splits inflate Pearson `r` by `+0.15–0.30` |
| Experimental noise floor | `~0.4–0.6 kcal/mol` SD across independent measurements | Claiming `RMSE < 0.3 kcal/mol` on diverse test sets signals data leakage |

## Stop / Reject Conditions

- **Reject** evaluating a mutation `ΔΔG` model on random mutation-level splits or overlapping PDB/UniProt homologs (`>30%` identity) and reporting it as unseen-protein generalization.
- **Reject** reporting only direct-mutation Pearson `r` without testing reverse-mutation antisymmetry (`r_d-r` and `<δ>`) when natural datasets are heavily skewed toward destabilizing mutations.
- **Stop** before pooling `ΔTm` (`°C`) directly with `ΔΔG` (`kcal/mol`) without an explicit thermodynamic conversion model and caveats.

## Acceptance Output

Return dataset provenance and sign convention, units, `(pH, T)` filters, deduplication rule, exact clustering tool/threshold (`MMseqs2` identity/coverage), direct + reverse metrics (`r`, `ρ`, `RMSE`, `MAE`, `r_d-r`, `<δ>`), and per-protein stratified performance.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-mutation-ddg-curation-and-evaluation.md)
