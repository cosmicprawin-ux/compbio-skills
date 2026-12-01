---
name: enzyme-kinetics-review
description: "Review enzyme initial-rate windows, Michaelis–Menten concentration coverage, nonlinear estimates and residual diagnostics."
---

# Review enzyme kinetics

1. Preserve the raw product or substrate traces, concentration and rate units, assay conditions, enzyme concentration, blank and replicates. Establish the initial linear range and confirm that the response is within calibration. For archived initial rates, record which progress-curve checks remain unavailable.
2. Plot or inspect rates against substrate concentration before selecting a kinetic model. Report distinct concentrations, coverage around the estimated half-saturation point, and whether the high-concentration data support a plateau. Fit in observed-rate space with a justified error model.
3. Report Km and Vmax with units, residual diagnostics, and uncertainty supported by the experimental design. Keep replicate measurements within their experimental conditions and use independent runs for biological inference. Compute kcat only when the amount of active enzyme is known.
4. Check implementation with known synthetic rates, a late-window bias control, and a deficient concentration series. If adding substrate inhibition or a mechanistic model, use independent evidence that the added parameters are identifiable.

[R Puromycin dataset documentation](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/Puromycin.html)

## Applying the evidence to the requested task

Inspect concentration-range coverage, residual patterns and parameter sensitivity before precision claims. A successful optimizer on an unsaturated near-linear series need not identify Km and Vmax separately. Archived initial rates support a rate-space fit even when raw progress curves are unavailable; report that missing initial-window evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/enzyme-kinetics-review.md)
