---
name: thermal-shift-assay-review
description: "Screen thermal-shift curves for interpretable apparent melting transitions and matched-condition shifts."
---

# Review thermal-shift assay curves

1. Record the assay chemistry and readout, temperature units and ramp, plate layout, buffer, sample concentration, solvent controls and replicate identities. Retain raw traces and group metadata. Match conditions before computing a shift.
2. Inspect the expected signal direction and temperature range. Check baselines, high initial fluorescence, clipping, aggregation and multiple transitions. Use a smoothing or fit method appropriate to the grid and readout. Record the estimator, fit window and smoothing sensitivity.
3. Report apparent melting temperature only when the relevant transition is supported. Withhold a single value for flat, unbracketed or unresolved multiphasic traces. For a matched condition contrast, summarize per-well values and propagate the appropriate replicate uncertainty.
4. Use a known shift and deficient-curve controls to verify an implementation. An apparent shift alone cannot establish equilibrium affinity or folding thermodynamics.

[DSFworld methods and curve-quality cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC11095082/)

## Applying the evidence to the requested task

Individual wells remain valid review units when condition grouping is absent. Report their apparent transitions and estimator sensitivity; withhold only an unsupported between-condition shift or thermodynamic interpretation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/thermal-shift-assay-review.md)
