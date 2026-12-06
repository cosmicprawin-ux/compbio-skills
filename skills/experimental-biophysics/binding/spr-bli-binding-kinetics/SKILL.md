---
name: spr-bli-binding-kinetics
description: "Review SPR and BLI phase, reference and unit handling and check global association and dissociation rate fits."
---

# Review SPR and BLI Binding Kinetics

Audit surface plasmon resonance (SPR, `RU`) and bio-layer interferometry (BLI, `nm`) sensorgrams, double-referencing, global 1:1 Langmuir kinetic fits (`k_on`, `k_off`, `Kd`), and mass-transport/dissociation identifiability.

## Decision Procedure & Commands

1. **Verify acquisition provenance and double-referencing before fitting:** Record instrument/chip/sensor type, temperature, buffer/DMSO matching, ligand capture level, analyte concentration series (in `M`, keeping `C = 0` blank cycles), association/dissociation phase timestamps (`s`), and whether reference-channel + buffer-blank double subtraction was already applied (never subtract twice).
2. **Fit global reversible 1:1 kinetics with shared `k_on` and `k_off`:** In a 1:1 model (`C` in `M`, `t` in `s`), association follows `R(t) = R_eq(C) * (1 - exp(-k_obs * t))` with `k_obs = k_on * C + k_off`, and dissociation decays from the exact phase-start response `R_d0 * exp(-k_off * (t - t_d))`.

```python
import numpy as np
from scipy.optimize import least_squares

# Global 1:1 kinetic residual across concentrations C_list (M), assoc (t_a, y_a), dissoc (t_d, y_d):
def resid_1to1(params, C_list, assoc_data, dissoc_data):
    kon, koff, Rmax = np.exp(params)  # log-parameterize positive rates/capacity
    res = []
    for C, (ta, ya), (td, yd) in zip(C_list, assoc_data, dissoc_data):
        kobs = kon * C + koff
        Req = Rmax * (kon * C / kobs)
        pred_a = Req * (1.0 - np.exp(-kobs * ta))
        R_d0 = Req * (1.0 - np.exp(-kobs * ta[-1]))
        pred_d = R_d0 * np.exp(-koff * td)
        res.extend([pred_a - ya, pred_d - yd])
    return np.concatenate(res)
# Derived quantities: Kd_M = koff / kon; residence_time_s = 1.0 / koff; t_half_s = np.log(2.0) / koff
```

3. **Keep steady-state vs kinetic claims strictly separate:** Steady-state equilibrium plateaus (`R_eq` vs `C`) identify `Kd` ONLY if curves truly reach plateau—they do NOT identify `k_on` and `k_off`. A dissociation-only segment can support an apparent `k_off`, NOT `k_on` or kinetic `Kd`. Remember residence time `τ = 1 / k_off` differs from dissociation half-life `t_{1/2} = ln(2) / k_off ≈ 0.693 / k_off`.

## Sanity Ranges & Worked Checks

| Diagnostic / Parameter | Typical Target / Rule | Failure / Artifact Signal |
| --- | --- | --- |
| Concentration coverage | Span `~0.1×` to `10× Kd` across `>= 5` serial dilutions | Concentrations far above/below `Kd` lose curvature |
| Dissociation decay observed | `>= 5–10%` signal decay during dissociation window | `< 5%` decay (`k_off * t_dissoc < 0.05`) -> only report upper bound on `k_off`! |
| Global fit residuals | Random around `0`, typically `< 1–2%` of `R_max` | Systematic S-shaped residuals signal mass transport, heterogeneity, or bulk-shift error |
| Mass transport / high `R_max` | Keep `R_max` low (`~20–100 RU` SPR); verify flow-rate independence | Linear initial association slope & flow-rate dependence = mass-transport limited |
| `τ` vs `t_{1/2}` | `τ = 1/k_off` (`s`), `t_{1/2} = 0.693/k_off` (`s`) | Confusing `τ` with `t_{1/2}` causes a `1.44x` error |

## Stop / Reject Conditions

- **Reject** reporting an exact `k_off` or kinetic `Kd` from a flat/short dissociation segment (`< 5%` decay)—report a justified bound (`k_off < ... s^-1`) instead.
- **Reject** promoting optimizer convergence or a low global `χ²` without inspecting per-concentration association/dissociation residual plots and checking flow-rate/mass-transport artifacts.
- **Stop** before extrapolating in-vitro `τ = 1/k_off` directly to in-vivo drug duration or clinical efficacy without PK/exposure/turnover modeling.

## Acceptance Output

Return instrument/units (`RU`/`nm`), double-referencing audit, concentration range (`M`), excluded injection-spike windows, global `(k_on, k_off, Kd, R_max, τ, t_{1/2})` with uncertainty method, residual/mass-transport checks, and explicit limits. See [source decisions and limits](../../../../references/guide-4ea4af16631f92e1.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/spr-bli-binding-kinetics.md)
