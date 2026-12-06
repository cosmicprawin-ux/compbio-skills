---
name: itc-binding-isotherm-review
description: "Check integrated ITC heats and fit a declared binding model with matched blanks, injection history, concentration units and residual diagnostics."
---

# Review an ITC Binding Isotherm

Audit integrated isothermal titration calorimetry (ITC) heats, matched blank/dilution corrections, exact injection dilution history, Wiseman `c`-value identifiability, and thermodynamic model fits.

## Decision Procedure & Commands

1. **Bind experimental metadata and matched blanks:** Record cell volume (`V0`, `mL`), macromolecule cell concentration (`[M]0`), syringe titrant concentration (`[L]0`), buffer/pH/salt, temperature (`T`, `K`), full injection volume schedule (`v_i`), and matched titrant-into-buffer blank heats. State explicitly whether raw thermogram baseline integration was reviewed.
2. **Propagate full dilution history (including excluded first injection):** Even if injection 1 (e.g., `0.4 µL` purge) is excluded from heat fitting, its physical volume STILL dilutes the cell and adds titrant to all subsequent injections.
3. **Check Wiseman `c`-value and thermodynamic consistency (`ΔG = ΔH - TΔS = RT ln(Kd)`):**

```python
import numpy as np

R_kcal = 1.987204e-3  # kcal/(mol*K)
T_K = 298.15
M0_M = 20e-6          # 20 uM macromolecule in cell
n_app = 1.0           # fitted apparent stoichiometry
Kd_M = 0.5e-6         # 500 nM fitted Kd
dH_kcal = -10.5       # observed enthalpy (kcal/mol)

wiseman_c = n_app * M0_M / Kd_M
dG_kcal = R_kcal * T_K * np.log(Kd_M)    # standard state 1 M: -8.59 kcal/mol
minus_TdS = dG_kcal - dH_kcal            # +1.91 kcal/mol
print(f"c={wiseman_c:.1f}, dG={dG_kcal:.2f}, dH={dH_kcal:.2f}, -TdS={minus_TdS:.2f} kcal/mol")
```

4. **Audit residuals and buffer/concentration confounders:** Inspect fit residuals across injection index (systematic waves signal wrong model or bad blank), parameter bounds, and replicate variation. Remember observed `ΔH_obs` includes buffer ionization enthalpy (`n_H * ΔH_ion`) if proton linkage occurs; never label `ΔH_obs` as intrinsic binding enthalpy without multi-buffer proton-linkage testing.

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical Usable Window | Diagnostic / Pitfall |
| --- | --- | --- |
| Wiseman `c`-value (`n * [M]0 / Kd`) | **`10 <= c <= 500`** (optimal sigmoid curvature; `1–10` low-c needs fixed `n`) | `c < 1` -> `ΔH` and `n` unidentifiable; `c > 1000` -> step function, `Kd` poorly bounded (use displacement ITC) |
| Final molar ratio `[L]/[M]` | Typically `>= 2.0 × n` (covers pre-, mid-, and post-transition plateau) | Incomplete saturation leaves baseline and `ΔH` poorly constrained |
| Apparent stoichiometry `n` | Near expected site count (e.g., `1.0 ± 0.1`) | `n = 0.7` often reflects concentration/active-fraction error—NOT proof of oligomerization |
| Enthalpy vs buffer linkage | Test in `>= 2` buffers with distinct `ΔH_ion` (e.g., phosphate vs Tris) | Proton uptake/release shifts `ΔH_obs` without changing `ΔG` |
| Energy units | `kcal/mol` (`1 kcal/mol = 4.184 kJ/mol`), `Kd` in `M` for `RT ln(Kd)` | Using `µM` directly inside `ln(Kd)` shifts `ΔG` by `+8.18 kcal/mol` at 298 K! |

## Stop / Reject Conditions

- **Reject** omitting a physically executed first injection from cell dilution/concentration propagation when excluding its heat peak from the fit.
- **Reject** claiming precise `Kd` from a step-function isotherm (`c > 1000`) or precise `ΔH` + `n` jointly from a hyperbolic low-`c` curve (`c < 1`) without displacement controls or constrained priors.
- **Stop** before reporting single-fit numerical covariance as total uncertainty (account for blank, concentration, and independent replicate error).

## Acceptance Output

Return cell/syringe concentrations, `V0`, `T`, injection schedule, blank-subtraction method, Wiseman `c`-value, `(Kd, ΔG, ΔH_obs, -TΔS, n)` with units and replicate uncertainty, residual check, and raw-thermogram scope. See [pytc methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5995568/).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/itc-binding-isotherm-review.md)
