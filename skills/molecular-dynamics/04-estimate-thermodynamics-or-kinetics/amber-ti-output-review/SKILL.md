---
name: amber-ti-output-review
description: "Audit Amber thermodynamic integration (TI) MDOUT dV/dlambda records, quadrature weights, softcore masks, decorrelation and convergence before integrating free-energy legs."
---

# Audit Amber Thermodynamic Integration (TI) Outputs

Inspect native Amber `pmemd` TI `MDOUT` logs for exact `clambda`, `timask`/`scmask` consistency, finite `DV/DL` statistics, quadrature rule (`trapezoidal` vs Gauss–Legendre), and error propagation before integrating a leg.

## Decision Procedure & Commands

1. **Bind native `MDOUT` logs to exact `mdin` decks and topology:** Verify every `λ` window's `MDOUT` records `icfe=1`, identical `timask1`/`timask2`, `scmask1`/`scmask2`, `ifsc`, `scalpha`/`scbeta`, `temp0`, and exact `clambda` value. Launcher/Slurm exit status never proves TI output completeness.
2. **Parse per-step `DV/DL` (never rely only on final `A V E R A G E S` without discarding burn-in) and integrate with exact quadrature weights:**

```python
import re, numpy as np
from pymbar import timeseries

def parse_amber_dvdl(mdout_path: str) -> np.ndarray:
    vals = []
    for line in open(mdout_path):
        m = re.search(r"DV/DL\s*=\s*([-+]?\d+\.\d+)", line)
        if m: vals.append(float(m.group(1)))
    return np.asarray(vals, float)

# For sorted lambdas (e.g., 0.0..1.0 uniform or Gauss-Legendre nodes + weights w_k):
# Per-window decorrelated mean & SE after burn-in:
means, ses = [], []
for f in sorted_mdout_files:
    dvdl = parse_amber_dvdl(f)
    t0, g, Neff = timeseries.detect_equilibration(dvdl)
    eq = dvdl[t0:]
    means.append(float(eq.mean()))
    ses.append(float(eq.std(ddof=1) / np.sqrt(max(Neff, 1.0))))
# Trapezoidal integration (for uniform/arbitrary clambda grid; use exact GL weights for Gauss-Legendre!):
dG_kcal = float(np.trapezoid(means, lambdas))
```

3. **Inspect `⟨dV/dλ⟩` curve smoothness, soft-core endpoint behavior, and MBAR cross-check:** Sharp spikes near `λ = 0` or `λ = 1` indicate missing soft-core scaling (`ifsc=1`) or too-coarse `λ` spacing (high quadrature bias!). If `ifmbar=1` was enabled, cross-check TI against MBAR—disagreement flags either quadrature curvature error or poor phase-space overlap.

## Sanity Ranges & Worked Checks

| Check / Parameter | Expected Healthy Contract | Failure / Pitfall |
| --- | --- | --- |
| Quadrature weights | Match `clambda` grid (`np.trapezoid` vs exact Gauss–Legendre weights) | Applying trapezoidal rule to Gauss–Legendre nodes without endpoints introduces bias |
| Soft-core endpoints (`λ -> 0, 1`) | Smooth finite `⟨DV/DL⟩` curve (`ifsc=1`, `scalpha=0.5`, `scbeta=12.0`) | Diverging `DV/DL` near endpoints (`|DV/DL| > 1000`) proves missing soft-core |
| Per-window `DV/DL` SE propagation | `SE(ΔG) = sqrt(sum((w_k * se_k)^2))` using decorrelated `Neff` | Using raw sample count underestimates TI SE by `3–10x` |
| `ifmbar=1` cross-check | `|ΔG_TI - ΔG_MBAR|` within combined `2 × SE` | Persistent gap signals insufficient `λ` density in high-curvature region |
| Units & sign | Amber `DV/DL` is in **`kcal/mol`** (`λ=0 -> λ=1` integrates `G(1) - G(0)`) | Verify `timask1` (`λ=0`) vs `timask2` (`λ=1`) sign direction! |

## Stop / Reject Conditions

- **Reject** integrating a TI leg when any `λ` window failed, truncated early, has `NaN`/`****` in `DV/DL`, or uses mismatched `timask`/`scmask`/`temp0`.
- **Reject** applying equal/trapezoidal weights to non-uniform Gauss–Legendre `clambda` nodes without endpoint values or exact quadrature weights.
- **Stop** if `⟨DV/DL⟩` shows sharp discontinuities or large first-half vs second-half drift—add intermediate `λ` windows or extend sampling before computing `ΔΔG`.

## Acceptance Output

Return per-window table `(clambda, n_samples, t0, g, Neff, mean_dvdl_kcal, se_dvdl_kcal)`, exact quadrature rule and weights, integrated `ΔG ± SE` (`kcal/mol`) per leg, TI-vs-MBAR cross-check if `ifmbar=1`, and sign-direction verification (`timask1 -> timask2`).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-ti-output-review.md)
