---
name: trajectory-pca
description: "Run and audit MD trajectory Principal Component Analysis (PCA) with explicit alignment selection, explained variance, cosine-content sampling checks and subspace overlap across replicas."
---

# Trajectory Principal Component Analysis (PCA)

Compute and interpret essential dynamics / PCA on aligned MD trajectories with explicit fit-vs-projection atom selections, cosine-content diffusion checks, and cross-replica subspace overlap before claiming collective functional motions.

## Decision Procedure & Commands

1. **Declare alignment selection, analysis selection, and common subspace explicitly:** Superpose frames onto a stable core (e.g., secondary-structure `CA` or backbone heavy atoms) to remove rigid-body translation/rotation—never include floppy terminal tails in the superposition fit, or rigid-body lever effects will dominate PC1! When comparing two conditions (e.g., apo vs holo or WT vs mutant), **concatenate matched trajectories first** and project both onto the **exact same shared eigenvectors**.
2. **Compute PCA, explained variance, and Hess cosine content (`c_i`) to detect random diffusion:**

```python
import MDAnalysis as mda, numpy as np
from MDAnalysis.analysis import align, pca

u = mda.Universe("system.tpr", "prod_imaged.xtc")
# Align trajectory in-memory/stream onto stable backbone core before PCA:
align.AlignTraj(u, u, select="protein and name CA and resid 5:70", in_memory=True).run()
pc = pca.PCA(u, select="protein and name CA and resid 5:70", align=False, mean=None, n_components=10).run()
proj = pc.transform(u.select_atoms("protein and name CA and resid 5:70"), n_components=5)

# Hess cosine content for PC k (c_k near 1.0 => random diffusive drift, NOT converged sampling!):
def cosine_content(pc_series: np.ndarray, k: int = 1) -> float:
    T = len(pc_series)
    t = np.linspace(0.0, 1.0, T)
    num = (2.0 / T) * (np.trapezoid(np.cos(k * np.pi * t) * pc_series, t) ** 2)
    den = np.trapezoid(pc_series ** 2, t)
    return float(num / max(den, 1e-12))

print("cumvar top-3:", np.round(pc.cumulated_variance[:3], 3), "cos_content(PC1):", round(cosine_content(proj[:, 0], 1), 3))
```

3. **Check replica subspace overlap (RMSIP):** Compute Root-Mean-Square Inner Product (`RMSIP`) across the top `n` PCs (`n = 5–10`) between independent replicas or trajectory halves (`RMSIP = sqrt((1/n) * sum_{i,j=1}^n (v_i · w_j)^2)`). Low overlap (`< 0.5`) proves the essential subspace has not converged.

## Sanity Ranges & Worked Checks

| Diagnostic | Typical Healthy Signal | Failure / Pitfall |
| --- | --- | --- |
| Cosine content `c_1` (`0–1`) | `< 0.2–0.3` (low cosine similarity to `cos(π t / T)`) | **`c_1 > 0.5–0.7`** proves PC1 is just random diffusive drift (unconverged sampling!) |
| Cross-replica `RMSIP` (`top 5–10 PCs`) | `>= 0.7` (well-converged shared essential subspace) | `< 0.5` means replicas explored distinct local basins |
| Fit vs analysis atoms | Exclude flexible N/C-terminal tails (`resid` trimmed explicitly) | Including disordered tails makes PC1–PC3 measure tail whipping, hiding core motion |
| Multi-condition comparison | Project apo + holo (or WT + mutant) onto ONE concatenated PC basis | Comparing separate PCA bases compares incompatible eigenvector directions! |
| Explained variance | Report cumulative variance of top 2–5 PCs (e.g., `40–75%`) | High PC1 variance with `c_1 > 0.7` is drift, NOT a functional transition |

## Stop / Reject Conditions

- **Reject** claiming a biologically meaningful conformational switch from PC1 when its Hess cosine content is high (`c_1 > 0.5`) or cross-replica `RMSIP < 0.5`.
- **Reject** comparing PC1/PC2 scatter plots generated from separately fitted PCA eigenvectors of two different simulations.
- **Stop** if PBC-unwrapped multimeric chains or floppy disordered termini were included in the alignment/covariance selection.

## Acceptance Output

Return fit/analysis atom selections, trajectory frame count/stride, top-5 eigenvalues & cumulative explained variance, Hess cosine content `(c_1, c_2, c_3)`, half-trajectory/replica `RMSIP`, and shared-basis confirmation for multi-condition comparisons.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-pca.md)
