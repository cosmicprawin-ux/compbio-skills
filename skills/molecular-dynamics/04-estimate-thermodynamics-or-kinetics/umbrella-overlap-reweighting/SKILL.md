---
name: umbrella-overlap-reweighting
description: "Audit umbrella-sampling window overlap, spring-constant unit conventions, WHAM/MBAR PMF reweighting and bootstrap uncertainty before interpreting barriers or binding profiles."
---

# Umbrella Sampling Overlap and WHAM/MBAR Reweighting

Audit harmonic umbrella-sampling windows for force-constant factor-of-2 conventions, adjacent histogram overlap, decorrelation, and WHAM/MBAR PMF uncertainty before reporting barriers or binding free energies.

## Decision Procedure & Commands

1. **Verify the exact harmonic potential convention (`1/2 * k` vs `k`) and units FIRST:** This is the #1 source of silent WHAM/MBAR errors!
   - **GROMACS / PLUMED:** `U(ξ) = 0.5 * k * (ξ - ξ0)^2` (k in `kJ/(mol·nm²)`).
   - **Amber (`disang` `rk2`/`rk3`):** `U(ξ) = k * (ξ - ξ0)^2` (NO `1/2` factor; `k` in `kcal/(mol·Å²)` -> multiply by `2` when passing to tools expecting `0.5 * k`!).
   - **Grossfield WHAM (`wham`):** Uses `0.5 * k * (ξ - ξ0)^2` by default; check exact flag documentation!
2. **Audit adjacent histogram overlap and compute MBAR PMF + decorrelated uncertainty:**

```python
import numpy as np
from pymbar import MBAR, timeseries

# Given K umbrella windows: centers x0 (K,), spring constants k_half (K,) for U = 0.5 * k * (x - x0)^2, samples x_list:
kBT = 1.987204e-3 * 300.0  # kcal/mol (use 8.314463e-3 * T for kJ/mol!)
sub_x, N_k = [], []
for x in x_list:
    t0, g, _ = timeseries.detect_equilibration(x)
    idx = timeseries.subsample_correlated_data(x[t0:], g=g)
    sub_x.append(x[t0:][idx]); N_k.append(len(idx))
x_all = np.concatenate(sub_x)
# Reduced bias potential matrix u_kn[k, n] = 0.5 * k_half[k] * (x_all[n] - x0[k])^2 / kBT
u_kn = 0.5 * k_half[:, None] * (x_all[None, :] - x0[:, None]) ** 2 / kBT
mbar = MBAR(u_kn, np.array(N_k))
ov = mbar.compute_overlap()["matrix"]
print("min neighbor overlap:", float(np.min(np.diag(ov, k=1))))
# Also check PMF time-drift (first half vs second half of each window) and per-window bootstrap SE!
```

3. **Separate histogram overlap from orthogonal convergence:** Overlapping 1D histograms certify reweighting connectivity along `ξ` ONLY—they do NOT guarantee that slow orthogonal degrees of freedom (protein loops, ligand orientation, buried waters) equilibrated inside every window. Compare PMFs from early vs late halves of every window and from forward vs backward pulling initializations.

## Sanity Ranges & Worked Checks

| Check / Parameter | Expected Healthy Range | Failure / Pitfall |
| --- | --- | --- |
| Spring convention (`1/2 k` vs `k`) | Explicitly verified against engine (`Amber` = `k`, `GROMACS`/`PLUMED` = `0.5 k`) | Factor-of-2 mismatch silently rescales entire PMF barrier! |
| Window spacing vs width (`σ = sqrt(kBT / k)`) | Adjacent centers spaced `~1.0–1.5 × σ` (sufficient histogram overlap) | Zero-count gaps disconnect WHAM/MBAR and create spurious cliffs |
| MBAR neighbor overlap `O[k, k+1]` | Typically `>= 0.03–0.05` across every adjacent window pair | `O[k, k+1] < 0.01` requires inserting intermediate umbrella windows |
| Window stationarity (1st vs 2nd half) | `|PMF_half2 - PMF_half1|` within `~0.5–1.0 kcal/mol` (or bootstrap SE) | Systematic shift indicates incomplete window relaxation |
| Radial/3D Jacobian correction (`r`) | Subtract `+2 * kBT * ln(r)` when converting 3D COM distance PMF to radial `W(r)` | Omitting `2 kBT ln(r)` biases unbinding `ΔG` by several `kcal/mol` |

## Stop / Reject Conditions

- **Reject** a WHAM/MBAR PMF if the `0.5 * k` vs `k` engine convention and energy/length units (`kJ/(mol·nm²)` vs `kcal/(mol·Å²)`) were not explicitly verified.
- **Reject** interpreting a PMF with disconnected histogram gaps (`O[k, k+1] ≈ 0`) or severe first-half vs second-half drift without adding windows and extending equilibration.
- **Stop** before reporting a 1D COM-distance PMF depth directly as `ΔG°_bind` without applying the `2 kBT ln(r)` Jacobian and standard-state volume correction (`1660 Å³`).

## Acceptance Output

Return engine & spring-constant convention (`0.5 k` vs `k`), units, temperature, `K` window centers/counts/decorrelation `(t0, g, Neff)`, minimum neighbor overlap, first- vs second-half PMF drift, Jacobian/standard-state status, and `PMF(ξ) ± SE`.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/umbrella-overlap-reweighting.md)
