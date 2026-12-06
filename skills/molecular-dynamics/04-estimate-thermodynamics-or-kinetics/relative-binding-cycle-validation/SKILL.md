---
name: relative-binding-cycle-validation
description: "Validate RBFE perturbation networks using cycle-closure hysteresis, edge sign conventions, weighted MLE graph reconciliation and experiment-matched ranking/error metrics."
---

# Relative Binding Free-Energy (RBFE) Cycle Validation

Audit RBFE perturbation networks (`OpenFE`, `Lomap`, `FEP+`, `pmx`) for edge directionality, cycle-closure hysteresis, weighted maximum-likelihood (MLE) global reconciliation (`cinnabar`), and honest experimental benchmarking.

## Decision Procedure & Commands

1. **Freeze edge sign convention and physical legs before aggregating:** For every directed edge `A -> B`, verify `ΔΔG(A -> B) = ΔG_complex(A -> B) - ΔG_solvent(A -> B) = ΔG_bind(B) - ΔG_bind(A)` (negative = `B` binds tighter than `A`). Confirm consistent net charge (`ΔQ = 0` or validated charge correction) and identical protein/water/cofactor setup across all edges.
2. **Audit closed-cycle hysteresis and solve weighted MLE node free energies:**

```python
import numpy as np

# Check closed-cycle hysteresis for every elementary cycle (e.g., 3-cycle A->B, B->C, C->A):
# Ideal sum = 0.0 kcal/mol; propagated uncertainty = sqrt(sum(se_e^2))
def cycle_closure(edge_dgs, edge_ses):
    hyst = float(np.sum(edge_dgs))
    se = float(np.sqrt(np.sum(np.asarray(edge_ses) ** 2)))
    return hyst, se, abs(hyst) / max(se, 1e-9)  # z-score > 2-3 flags broken edge/sampling!

# Weighted least-squares (MLE) node estimation: minimize sum_e ((G_j - G_i - dG_e) / se_e)^2
# with anchor gauge sum(G_i) = 0 (or pinned experimental mean offset reported separately!).
```

3. **Separate relative `ΔΔG` ranking from absolute-offset `ΔG` comparison:** Converting MLE relative node values `G_i` to absolute `ΔG_bind` requires anchoring by a mean experimental offset (disclose this single fitted shift explicitly!). Report both edge-level and node-level `RMSE`, `MUE`, Pearson `r`, Spearman `ρ`, and Kendall `τ` with bootstrap `95% CIs`.

## Sanity Ranges & Worked Checks

| Network Diagnostic | Typical Healthy Standard | Red Flag / Failure Mode |
| --- | --- | --- |
| Graph connectivity & redundancy | Every ligand has degree `>= 2` (lies in `>= 1` closed cycle) | Star/tree graph has zero cycle-closure diagnostics |
| Cycle-closure hysteresis (`|Σ ΔΔG|`) | Commonly `< 1.0 kcal/mol` and `|hyst| / SE_cycle <= 2.0` | `> 1.5–2.0 kcal/mol` signals flipped binding mode, slow loop/water, or protonation error |
| Edge symmetry (`A->B` vs `B->A`) | `|ΔΔG(A->B) + ΔΔG(B->A)| <= 2 * SE` | Strong forward/reverse asymmetry signals hysteresis |
| Experimental `MUE` / `RMSE` | State-of-art congeneric RBFE: `~0.8–1.2 kcal/mol` MUE | `MUE > 2.0 kcal/mol` warrants checking protonation, pose, or assay mismatch |
| Assay conversion (`IC50` -> `ΔG`) | `ΔG ≈ RT ln(Ki)` (`0.592 * ln(Ki_M)` at `298 K`); `IC50` only valid for matched competitive mechanism | Mixing `IC50` across different `[S]/Km` assays corrupts relative `ΔΔG` |

## Stop / Reject Conditions

- **Reject** hiding large cycle-closure errors (`> 2 kcal/mol`) behind MLE graph smoothing without identifying and diagnosing the offending edge(s) (`complex` vs `solvent` leg).
- **Reject** claiming `ΔG_bind` absolute accuracy when an experimental mean shift was fitted post-hoc without disclosing that offset.
- **Stop** before treating small cycle closure (`< 0.5 kcal/mol`) as proof of experimental accuracy (cycle closure checks internal sampling consistency, NOT systematic force-field error).

## Acceptance Output

Return network topology summary (`N_ligands`, `N_edges`, `N_cycles`), per-edge `(ΔG_com, ΔG_solv, ΔΔG ± SE)`, cycle-closure hysteresis table (`hyst`, `SE`, `z-score`), MLE node estimates (plus disclosed offset if mapped to `ΔG_bind`), and bootstrap-CI experimental metrics.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/relative-binding-cycle-validation.md)
