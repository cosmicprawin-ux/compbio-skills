---
name: md-sampling-review
description: "Review observable-specific MD support, learned-CV assumptions and independent IDP validation."
---

# MD Sampling Convergence, Block-Error, and Observable Audit

Evaluate burn-in sensitivity, autocorrelation/block-error plateaus, multi-replica variance, enhanced-sampling/CV assumptions, and observable-specific support without conflating RMSD plateaus with global equilibrium.

## Decision Procedure & Commands

1. **Bind trajectory/timebase identity and reject nonfinite records first:** Concatenate segments by validated physical step/time intervals (never filenames alone), rejecting `NaN`/nonpositive `dt`, nonfinite times, or invalid periodic cells before computing statistics (`NaN` silently bypasses `>` checks).
2. **Audit burn-in sensitivity, autocorrelation (`g`), and block-error plateaus** across multiple block widths and independent replicas:

```python
import numpy as np
from pymbar import timeseries

# Observable array x(t) after checking np.all(np.isfinite(x)):
t0, g, Neff = timeseries.detect_equilibration(x)  # candidate burn-in; test sensitivity to t0!
x_eq = x[t0:]
# Flyvbjerg-Petersen block-error curve across block counts B:
for n_blocks in (4, 8, 16, 32):
    L = len(x_eq) // n_blocks
    if L < 5: continue
    means = x_eq[: n_blocks * L].reshape(n_blocks, L).mean(axis=1)
    se = float(means.std(ddof=1) / np.sqrt(n_blocks))
    print(f"B={n_blocks:2d}, block_len={L:5d}, mean={means.mean():.4f}, block_SE={se:.4f}")
```

3. **Distinguish equilibrium populations from physical kinetics and model error:** For biased/enhanced MD or translational water MC, record the exact reweighting estimator (MC moves can yield equilibrium distributions, NOT physical exchange kinetics). For learned CVs, audit hidden orthogonal slow modes and differentiability. For IDPs, compare full local/global distributions and retain forward-model uncertainty separately from force-field error.

## Sanity Ranges & Worked Checks

| Diagnostic | Healthy Convergence Signal | Failure / Pitfall |
| --- | --- | --- |
| Effective sample size `Neff = N / g` | `Neff >= 20–50` per observable; `g << N` | `g ≈ N` means trajectory is shorter than 1 correlation time |
| Block-error curve (`SE` vs block size) | Rises then **plateaus** as block length exceeds `τ_corr` | Monotonically rising `SE` proves blocks remain correlated |
| Independent replicas (`>= 3`) | Between-replica variance comparable to within-replica block SE | Disjoint replica means prove trapped local basins (even with flat RMSD!) |
| Burn-in sensitivity (`t0`) | Mean stable across `t0 = 10%, 25%, 50%` discard windows | Mean shifts monotonically with `t0` -> non-stationary drift |
| RMSD plateau check | Necessary for local relaxation only | A flat backbone RMSD NEVER proves global conformational equilibrium |

## Stop / Reject Conditions

- **Reject** reporting naive `SD / sqrt(N_frames)` as the uncertainty of time-correlated MD frames.
- **Reject** claiming global equilibration from a single short replica or flat RMSD trace without checking multi-replica agreement, repeated state transitions, and block-SE plateauing.
- **Stop** before using a restricted orthorhombic DCD helper on triclinic cells, residence kinetics, or reweighting tasks (use full triclinic-aware readers).

## Acceptance Output

Return topology/trajectory digests, observable selection/units, nonfinite-value check, burn-in sensitivity `(t0, g, Neff)`, block-error curve across widths, per-replica means/SE, and separate sampling vs force-field conclusions. See [native procedure](../../../../references/guide-a0a165496fe404ec.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-sampling-review.md)
