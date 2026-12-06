---
name: plumed-collective-variable-audit
description: "Design and audit PLUMED collective variables, well-tempered metadynamics bias parameters, reweighting weights and block-error convergence diagnostics before interpreting free-energy surfaces."
---

# PLUMED Collective Variable and Convergence Audit

Audit PLUMED collective variable (CV) definitions, well-tempered metadynamics (WT-MetaD) parameters, `c(t)` reweighting, and block-averaged free-energy error before reporting a free-energy surface (FES).

## Decision Procedure & Commands

1. **Validate CV physics, PBC wrapping, and unbiased fluctuation width (`σ`):** Ensure every multi-chain/ligand CV handles periodic boundaries explicitly (`WHOLEMOLECULES` before `COM`/`DISTANCE`/`COORDINATION`). Measure unbiased equilibrium CV standard deviation `σ_unbiased` in short MD and set Gaussian width `SIGMA ≈ 0.3–0.5 * σ_unbiased`—never guess `SIGMA` blindly.
2. **Audit WT-MetaD parameters in `plumed.dat` and inspect `COLVAR`/`HILLS`:**

```bash
# Minimal auditable PLUMED well-tempered metadynamics deck (units: nm, ps, kJ/mol by default):
# WHOLEMOLECULES ENTITY0=1-2000 ENTITY1=2001-2045
# d: DISTANCE ATOMS=com_pocket,com_lig
# METAD ARG=d SIGMA=0.05 HEIGHT=1.2 PACE=500 BIASFACTOR=10 TEMP=300 FILE=HILLS GRID_MIN=0.0 GRID_MAX=3.0
# Inspect time-evolution of FES (stride every 1000 hills) and check diffusive recrossing:
plumed sum_hills --hills HILLS --mintozero --stride 1000 --outfile fes_stride_
```

3. **Verify diffusive recrossing, Gaussian height decay, and block-error convergence:** A converged WT-MetaD run must show multiple back-and-forth transitions across the barrier in `COLVAR` AFTER Gaussian heights decay substantially, plus stable `ΔF(t)` across time strides and a plateauing block-analysis error curve (`F(s)` reweighted via Tiwary–Parrinello `c(t)` / `rbias = bias - rct`).

```python
import numpy as np
# Check recrossing & c(t)-reweighted free-energy convergence across blocks (kBT in kJ/mol at 300 K = 2.4943):
kBT = 8.314463e-3 * 300.0
# log_w = (bias - rct) / kBT  (from COLVAR metad.rbias after discarding initial transient!)
log_w = rbias[burnin:] / kBT
w = np.exp(log_w - np.max(log_w))
# Split w and cv into B equal time blocks -> compute weighted histogram F_b(s) = -kBT * ln(p_b(s)) and block SE
```

## Sanity Ranges & Worked Checks

| Parameter / Diagnostic | Typical WT-MetaD Guidance | Failure / Pitfall |
| --- | --- | --- |
| PLUMED default units | `nm`, `ps`, `kJ/mol`, `rad` (`UNITS` overrides explicitly) | Mixing `Å` or `kcal/mol` into `SIGMA`/`HEIGHT` silently distorts bias |
| `SIGMA` | `~0.3–0.5 × σ_unbiased` of CV in target basin | Too large blurs barriers; too small stalls filling |
| `HEIGHT` & `PACE` | `~0.5–1.5 kJ/mol` (`~0.2–0.6 kBT`), `PACE = 500–2500` steps (`1–5 ps`) | Too large/fast drives irreversible non-equilibrium structural unfolding |
| `BIASFACTOR` (`γ`) | Typically `5–20` (`γ ≈ ΔF_barrier / (2–3 kBT)`) | `γ` too small never crosses barrier; `γ` too large explores unphysical high-energy states |
| Diffusive transitions | Multiple (`>= 3–5`) complete round-trip crossings after filling | Single one-way escape + flat hills = hysteresis / hidden slow orthogonal CV! |

## Stop / Reject Conditions

- **Reject** claiming a converged FES when `COLVAR` shows only one-way barrier crossing or hysteresis (indicates a missing slow orthogonal degree of freedom, e.g., loop gating or buried-water exchange).
- **Reject** reweighting biased trajectories using raw `metad.bias` instead of `metad.rbias` (`bias - c(t)`) during non-stationary bias growth.
- **Stop** if `WHOLEMOLECULES` was omitted on a multimeric/ligand complex crossing periodic box boundaries (causes sudden box-length CV jumps).

## Acceptance Output

Return PLUMED version, exact `plumed.dat` digest, units, `WHOLEMOLECULES` verification, `SIGMA`/`HEIGHT`/`PACE`/`BIASFACTOR`, round-trip transition count, time-stride `ΔF(t)` trace, and block-averaged `F(s) ± SE` plateau check.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plumed-collective-variable-audit.md)
