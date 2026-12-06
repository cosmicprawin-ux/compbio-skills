---
name: adme-pk-exposure-validation
description: "Validate concentration–time units, observed exposure, terminal-tail diagnostics and conditional clearance labels; distinguish analytical ADME controls from measured pharmacokinetic evidence."
---

# Validate ADME/PK exposure calculations

1. Preserve subject/profile identifiers, route, dose basis, body weight, sampling times, matrix, concentration units, BLQ/LLOQ flags and assay provenance. Keep repeated dosing, nonzero predose concentrations and baseline decisions explicit.
2. Normalize units before calculations. Dose in mg/kg needs a weight to produce mg. The tested concentration normalization distinguishes mg/L, µg/mL and ng/mL; reject unknown units, negative values and duplicate/unordered time points.
3. Report observed Cmax/Tmax and AUC over the sampled interval with the declared interpolation rule. Record whether increasing and declining intervals use linear or log trapezoids.
4. Treat terminal-phase selection as a reviewed assumption. Retain the chosen samples, slope, fit diagnostics, half-life, extrapolated fraction and sensitivity/coverage limitations. Keep route and bioavailability in clearance interpretation. Oral dose/AUC estimates CL/F. Absolute clearance requires independently supported bioavailability or appropriate IV evidence.
   Withhold unsupported conclusions when baseline or terminal-tail issues remain.
5. For in-vitro ADME calculations, retain assay units, protein/cell concentration, binding and depletion assumptions. Microsomal half-life/protein conversion is not an in-vivo hepatic-clearance prediction; IVIVE/PBPK require additional inputs and validation.

For supplied exposure profiles, check declared value/unit identity, trapezoidal integration, terminal-window eligibility and the assumptions needed for clearance or microsomal conversion. An analytical conversion is not a dosing or PBPK optimizer; a separately selected implementation must expose actual diagnostics and unsupported cases.

[Runtime and measurement/assumption boundaries](../../../../references/guide-bb02c69626416d0d.md) records the public PK data and analytical controls.

## Applying the evidence to the requested task

Report supported observed Cmax/Tmax and sampled-interval AUC even when terminal-tail, predose or missing-bioavailability evidence prevents an infinity extrapolation or clearance interpretation. Preserve the failing diagnostic and affected output separately.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/adme-pk-exposure-validation.md)
