---
name: absolute-binding-restraint-validation
description: "Validate ABFE restraint geometry, correction eligibility, approximation and signed standard-state accounting."
---

# Validate Absolute Binding Free-Energy (ABFE) Restraints

Audit Boresch orientational/distance restraints, Jacobian/RRHO analytic standard-state corrections (`V0 = 1660 Å³`), collinearity singularities, and exact cycle sign accounting for absolute binding free energies.

## Decision Procedure & Commands

1. **Verify the 6 Boresch anchor atoms and collinearity stability:** Choose 3 rigid receptor heavy atoms (`a, b, c`) and 3 rigid ligand heavy atoms (`A, B, C`) forming 1 distance (`r = c-A`), 2 angles (`θA = b-c-A`, `θB = c-A-B`), and 3 dihedrals (`φA`, `φB`, `φC`). Ensure `θA` and `θB` stay far from `0°` or `180°` (collinearity causes numerical instability and invalidates `sin(θ)` Jacobian approximations!).
2. **Compute the analytic Boresch standard-state restraint correction (`ΔG_restr_off`) with exact units and sign:**

```python
import math

# Analytic Boresch restraint release free energy (decoupled ligand -> 1 M standard state, V0 = 1660.539 Å^3):
# Formula: dG_restr_off = -RT * ln( (8 * pi^2 * V0) / (r0^2 * sin(thA0) * sin(thB0))
#           * sqrt(k_r * k_thA * k_thB * k_phA * k_phB * k_phC) / (2 * pi * RT)^3 )
# CRITICAL: Verify whether k is defined in U = 0.5 * k * dx^2 (standard below) or U = k * dx^2!
def boresch_dg_off_kcal(r0_A, thA0_rad, thB0_rad, k_r, k_thA, k_thB, k_phA, k_phB, k_phC, T_K=298.15):
    RT = 1.987204e-3 * T_K        # kcal/mol
    V0 = 1660.539                 # Å^3 per molecule at 1 M standard state (10^27 / N_A)
    pref = (8.0 * math.pi**2 * V0) / (r0_A**2 * math.sin(thA0_rad) * math.sin(thB0_rad))
    ks = math.sqrt(k_r * k_thA * k_thB * k_phA * k_phB * k_phC) / ((2.0 * math.pi * RT) ** 3)
    return -RT * math.log(pref * ks)  # typically negative (favorable release of decoupled ligand into V0)
```

3. **Verify full ABFE thermodynamic cycle sign accounting:**
   `ΔG°_bind = ΔG_solv(decouple) - ΔG_com(restrain + decouple) - ΔG_restr_off + ΔG_sym + ΔG_charge`
   *(Always check exact leg direction! Releasing restraints on the decoupled ligand into `V0` is entropically favorable (`ΔG_restr_off < 0`); turning restraints ON from `1 M` into the bound pose is unfavorable (`+ΔG_restr_on = -ΔG_restr_off > 0`), so binding free energy becomes MORE positive/less favorable by `|ΔG_restr_off|` when reversing the decoupled state!)*

## Sanity Ranges & Worked Checks

| Check / Parameter | Valid Operating Range | Critical Failure / Singularity |
| --- | --- | --- |
| Standard volume `V0` (`1 M`) | `1660.54 Å³` (`1.66054 nm³`) | Using `1 nm³` shifts `ΔG°_bind` by `~0.30 kcal/mol` |
| Angle equilibrium (`θA0`, `θB0`) | Strictly inside **`[45°, 135°]`** (avoid `<30°` or `>150°`) | Near `0°` or `180°` -> `sin(θ) -> 0`, dihedral flips & RRHO breaks! |
| Spring-constant factor (`0.5 k` vs `k`) | Match exact engine (`U = 0.5 k Δx²` vs Amber `U = k Δx²`) | Factor-of-2 error across 6 DOFs shifts `ΔG` by `3 * RT * ln(2) ≈ 1.23 kcal/mol`! |
| Typical `|ΔG_restr_off|` magnitude | Usually `~6–12 kcal/mol` (`k_r ~ 10 kcal/(mol·Å²)`, `k_ang ~ 10–50`) | Getting `+10` vs `-10` wrong causes a `20 kcal/mol` binding error |
| Weak restraints / multi-pose | Check numerical integration vs RRHO analytic formula | Very weak `k` allows full `2π` torsion wrap, violating Gaussian RRHO limit |

## Stop / Reject Conditions

- **Reject** any Boresch anchor set where `θA` or `θB` approaches collinearity (`< 30°` or `> 150°`) or uses flexible loop/terminal atoms.
- **Reject** combining analytic `ΔG_restr_off` with an unverified sign convention or unverified `0.5 k` vs `k` force-constant definition.
- **Stop** if the ligand has rotational symmetry (`σ > 1`) or multiple equivalent binding poses without applying the symmetry correction (`-RT ln(σ)` when restraints lock a single symmetric orientation).

## Acceptance Output

Return 6 anchor atom IDs, equilibrium `(r0, θA0, θB0, φA0, φB0, φC0)`, exact `0.5 k` vs `k` convention and units, RRHO vs numerical integration check, signed `ΔG_restr_off` (`kcal/mol`), symmetry/charge corrections, and full ABFE cycle sum.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/absolute-binding-restraint-validation.md)
