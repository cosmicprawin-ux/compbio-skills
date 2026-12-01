---
name: itc-binding-isotherm-review
description: "Check integrated ITC heats and fit a declared binding model with matched blanks, injection history, concentration units and residual diagnostics."
---

# Review an ITC binding isotherm

1. Retain the sample and blank identities, buffer, temperature, cell volume, titrant and stationary concentrations, and injection volumes. Identify integrated heats and their units. Pair blank and sample by injection design before subtracting or fitting a dilution model.
2. Propagate the full injection history through the cell dilution model. Document excluded points and rationale. An excluded first injection still influences subsequent concentrations if it physically occurred.
3. Fit the simplest supported binding model with declared weights or a noise model. Inspect coverage before, through, and after the transition, residuals across injection number, parameter bounds, and concentration sensitivity. Report the affinity convention, enthalpy sign and units, and stoichiometry or active fraction. Observed enthalpy can include buffer-ionization/proton-linkage contributions; do not call it intrinsic binding enthalpy without an appropriate model. A nonunit apparent stoichiometry or competent fraction can also reflect concentration, activity or model errors and does not by itself establish oligomerization.
4. Use a known synthetic recovery control and a mismatched-blank control for an implementation check. For inference, account for blank, concentration and replicate uncertainty. State whether raw thermogram integration was reviewed.

[pytc methods and calcium–EDTA examples](https://pmc.ncbi.nlm.nih.gov/articles/PMC5995568/)

## Applying the evidence to the requested task

Integrated-heat review is valid when raw thermogram integration is unavailable; identify that boundary instead of inventing a baseline correction. Keep blank, concentration and replicate uncertainty separate from numerical fit residuals. Return the corrected-heat/fit evidence and conclusions supported by those inputs.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/itc-binding-isotherm-review.md)
