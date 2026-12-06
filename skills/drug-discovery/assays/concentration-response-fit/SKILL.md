---
name: concentration-response-fit
description: "Review or fit normalized concentration–response data with explicit units, replicate structure, midpoint coverage, and curve diagnostics."
---

# Fit a concentration–response midpoint

1. Preserve dose units, assay signal, response direction, plate controls, replicate identity, and the original series. Normalize using the assay controls and convert concentrations to molar. Treat zero-dose wells as controls outside the log-concentration fit.
2. Select the response model and justify any parameter bounds or fixed plateaus. Fit a four-parameter logistic model on log concentration when the data support both plateaus. Record what the fitted midpoint represents. Relative half-span and absolute 50 percent inhibition need separate reporting if they differ.
3. Preserve technical replicates and independent runs. Document averaging or weighting and report variation at the independent-run level. Check dose coverage, observed response bracketing, residuals, parameter bounds, and fit uncertainty before reporting a midpoint.
4. Flag partial-range or flat curves. Use a directional bound when the data and assay support it. For a numerical implementation, test equivalent concentration units and recover a known midpoint from a synthetic series.

[NIH Assay Guidance Manual](https://www.ncbi.nlm.nih.gov/books/NBK91994/), [SciPy 1.13 curve fitting](https://docs.scipy.org/doc/scipy-1.13.1/reference/generated/scipy.optimize.curve_fit.html)

## Applying the evidence to the requested task

For a new numerical implementation, specify model parameterization, bounds, initialization and noise/weighting and use the stated recovery/unit controls. For review of an existing fit, inspect its saved fit and range diagnostics without requiring a new benchmark. Optimizer termination alone does not establish identifiable plateaus or a precise midpoint.

If using SciPy curve_fit, retain sigma and absolute_sigma: covariance rescales with residual variance by default, and the returned parameter covariance is a local linear approximation. Inspect covariance conditioning and assay-level uncertainty rather than treating that matrix as independent-run reproducibility.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/concentration-response-fit.md)
