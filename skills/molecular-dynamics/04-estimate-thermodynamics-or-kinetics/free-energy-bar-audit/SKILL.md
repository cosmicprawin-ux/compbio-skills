---
name: free-energy-bar-audit
description: "Audit signed BAR data and estimator-specific convergence diagnostics without promoting arithmetic agreement to sampling acceptance."
---

# Audit Signed BAR, MBAR, and Free-Energy Convergence

Audit equilibrium BAR/MBAR/TI or nonequilibrium work free-energy calculations with verified reduced potentials, sign conventions, overlap/decorrelation checks, and separate arithmetic versus sampling conclusions.

## Decision Procedure & Commands

1. **Bind ensemble and sign conventions:** Distinguish equilibrium neighbor-state energy differences from explicitly driven nonequilibrium work (never pool them; driven work requires [nonequilibrium-work-batch-audit](../nonequilibrium-work-batch-audit/SKILL.md)). Record temperature `T`, energy units (`kcal/mol`, `kJ/mol`, or dimensionless `kT`), physical leg, repeat, and producing Hamiltonians.
2. **Form the PyMBAR 4 reduced-potential matrix cleanly:** For common-temperature NVT molar energies `U`, form `u_kn = U / (R * T)` (`R = 1.987204e-3 kcal/(mol·K)` or `8.314463e-3 kJ/(mol·K)`). Require a complete `K x N` matrix and count vector `N_k` with `sum(N_k) == N`. Apply any keep/subsample mask to the **same columns across all `K` rows** and recompute `N_k`; supply `x_kindices` if columns are not state-contiguous.
3. **Run PyMBAR 4 (`compute_free_energy_differences`) and inspect overlap & time-reversal convergence:**

```python
import numpy as np
from pymbar import MBAR, timeseries, other_estimators

# Equilibration + decorrelation per state (apply indices consistently to u_kn columns and origin labels)
t0, g, Neff = timeseries.detect_equilibration(u_k_series)
idx = timeseries.subsample_correlated_data(u_k_series[t0:], g=g)
# PyMBAR 4 API (returns dict with 'Delta_f' and 'dDelta_f' in dimensionless kT; do NOT tuple-unpack like v3):
mbar = MBAR(u_kn, N_k)
res = mbar.compute_free_energy_differences(compute_uncertainty=True)
ov = mbar.compute_overlap()["matrix"]  # K x K overlap matrix; inspect off-diagonal neighbor entries
RT_kcal = 1.987204e-3 * T_kelvin       # e.g., at 298.15 K -> 0.59248 kcal/mol; at 300 K -> 0.59616 kcal/mol
dG_kcal = res["Delta_f"][0, -1] * RT_kcal
dG_err  = res["dDelta_f"][0, -1] * RT_kcal
```

4. **Separate arithmetic reproduction from sampling acceptance:** Check neighbor overlap (`ov[k, k+1]`), forward vs reverse cumulative `ΔG(t)` curves, block sensitivity, and independent repeats. For TI, inspect `dU/dλ` smoothness and quadrature spacing separately (an overlap matrix does not certify TI integration). Retain historical convergence failures even if final BAR arithmetic reproduces.

## Sanity Ranges & Worked Checks

| Diagnostic | Typical Guidance (Context-Dependent) | Failure / Pitfall |
| --- | --- | --- |
| PyMBAR 4 API | `res["Delta_f"]` (`f_j - f_i` dimensionless), `other_estimators.bar(...)` | Tuple-unpacking v4 dict or copying v3 camelCase calls fails |
| `RT` unit check (`300 K`) | `0.5962 kcal/mol` or `2.4943 kJ/mol` | Mixing `kJ/mol` and `kcal/mol` (`4.184x` error) |
| Neighbor overlap `O[k, k+1]` | Commonly inspected against `>= 0.03` (illustrative, not universal) | Zero/disconnected overlap invalidates MBAR variance |
| Forward vs reverse cumulative `ΔG` | Both plateau consistently; agreement within uncertainty | Drift as early data enter signals incomplete equilibration |
| Incomplete `u_kn` entries | Reject and fix missing evaluations | Zero-filling missing energies corrupts the estimator |

## Stop / Reject Conditions

- **Reject** if `u_kn` has `NaN`/infinite entries, missing state evaluations zero-filled, or mismatched `sum(N_k) != u_kn.shape[1]`.
- **Reject** promoting arithmetic agreement (reproducing a historical BAR value) to sampling acceptance when overlap windows are disconnected or forward/reverse cumulative estimates diverge.
- **Stop** before using a single `RT` scalar conversion when states differ in temperature (use full reduced potential `u_k(x)`).

## Acceptance Output

Return signed `ΔG` per leg/repeat/cycle with units and `RT`, uncertainty convention (`dDelta_f` vs repeat SE), `t0`/`g`/`Neff`, neighbor overlap minimum, forward/reverse convergence summary, PyMBAR version (`4.0.x`/`4.1+`/`4.2+`), and separate arithmetic vs sampling verdicts. See [TI/nonequilibrium details](../../../../references/guide-2b74ddae1c1b9ce8.md), [source-located decisions](../../../../references/guide-261257653f57db03.md), [PyMBAR 4 docs](https://pymbar.readthedocs.io/en/4.0.3/mbar.html), and [portable numerical controls](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/ensemble-numerical-controls/SKILL.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/free-energy-bar-audit.md)
