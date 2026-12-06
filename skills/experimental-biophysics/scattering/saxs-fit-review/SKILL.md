---
name: saxs-fit-review
description: "Audit a SAXS curve and model fit with matched grids/errors, sample-quality and ambiguity checks; distinguish supplied-fit review from structural inference."
---

# Review SAXS Evidence and a Supplied Model Fit

Audit small-angle X-ray scattering (SAXS) data quality, Guinier/Porod/P(r) diagnostics, and model-fit residuals on matched `q`-grids without over-interpreting 1D curves as unique 3D structures.

## Decision Procedure & Commands

1. **Declare task scope and match experimental vs fitted `q`-grids:** Distinguish auditing a supplied fit from evaluating raw scattering quality or optimizing a new ensemble. Record `q` units (`Å^-1` vs `nm^-1`; `1 Å^-1 = 10 nm^-1`), buffer subtraction, concentration series, and omitted low-/high-`q` points.
2. **Compute standardized residuals and Guinier `Rg` independently:**

```python
import numpy as np

# Load matched experimental (q, I_exp, sigma) and model I_mod on identical finite increasing q-grid:
assert np.all(np.diff(q) > 0) and np.all(np.isfinite(I_exp)) and np.all(sigma > 0)
resid = (I_exp - I_mod) / sigma
chi2_mean = float(np.mean(resid ** 2))  # note: reduced chi^2 divides by (N - p_eff), not always N
# Guinier check: ln(I(q)) ≈ ln(I(0)) - (Rg^2 / 3) * q^2  (for q * Rg <= ~1.3 globular; shape-dependent!)
mask = (q >= q_min) & (q <= q_max)
slope, intercept = np.polyfit(q[mask] ** 2, np.log(I_exp[mask]), 1)
Rg = float(np.sqrt(-3.0 * slope))
I0 = float(np.exp(intercept))
print(f"chi2_mean={chi2_mean:.2f}, Rg={Rg:.2f}, q_max*Rg={q[mask][-1]*Rg:.2f}")
```

3. **Gate structural interpretation on sample QC and ambiguity:** Compare models ONLY on identical `(q, I_exp, sigma)` arrays and nuisance parameters (scale, background, hydration layer `c2`, excluded volume `c1`). Inflating `sigma` lowers `χ²` without improving the model. Evaluate `P(r)` stability across justified `D_max` choices and check concentration dependence for aggregation/interparticle interference.

## Sanity Ranges & Worked Checks

| Diagnostic | Typical Globular Guidance | Pitfall / Caution |
| --- | --- | --- |
| `q` units | `Å^-1` (`0.01–0.5 Å^-1`) or `nm^-1` (`0.1–5.0 nm^-1`) | Mixing `Å^-1` and `nm^-1` shifts `Rg` and `D_max` by 10x |
| Guinier `q * Rg` window | Often `<= 1.3` for globular spheres (elongated/IDP narrower) | Do NOT treat `1.3` as a universal cutoff; check residual curvature |
| `χ²` (`mean(resid^2)`) | `~1.0` when `sigma` is well-calibrated; inspect residual runs vs `q` | Low `χ² < 0.5` signals overestimated `sigma`; systematic runs signal model mismatch |
| Sign runs vs CorMap | Longest consecutive sign run is descriptive | NOT a CorMap P-value without the exact CorMap statistical test & correction |
| `P(r)` & `D_max` | Smooth return to `0` at `D_max`; `Rg(P(r))` consistent with Guinier `Rg` | Never tune `D_max` solely to force agreement with a crystal structure |

## Stop / Reject Conditions

- **Reject** ranking two structural models from header `χ²` alone when they used different `q`-ranges, error bars (`sigma`), background offsets, or software versions (e.g., FoXS vs CRYSOL).
- **Reject** claiming a unique atomic 3D interface or linker conformation from a 1D SAXS curve alone (report ambiguity across adequately explored alternatives).
- **Stop** if low-`q` upturn (aggregation) or downturn (repulsion) is present without concentration-series extrapolation or SEC-SAXS confirmation.

## Acceptance Output

Return matched `(q, I_exp, sigma)` grid audit and units, omitted-point list, `χ²` and residual-vs-`q` diagnostics, Guinier `Rg`/`I(0)` and `q*Rg` bounds, available sample-purity/concentration QC, and explicit structural-ambiguity limits. Consult [2017 SAXS guidelines decisions](../../../../references/guide-3a282ec6e63acb30.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/saxs-fit-review.md)
