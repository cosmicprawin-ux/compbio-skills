---
name: fluorescence-anisotropy-binding
description: "Review direct fluorescence anisotropy binding titrations, polarization conversion, background and G correction, ligand depletion and brightness-dependent response before estimating affinity."
---

# Review fluorescence anisotropy binding

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Preserve parallel and perpendicular intensities, blanks, detector G calibration, total tracer and partner concentrations, and replicate identities. Subtract the matched blank in each intensity channel before forming ratios. Verify the units of concentration and whether the export uses anisotropy, polarization or milli-units.
2. Calculate r = (Iparallel − G Iperpendicular)/(Iparallel + 2 G Iperpendicular). Polarization P uses one perpendicular contribution in the denominator, and r = 2P/(3−P). Bind G to the convention used by the export and formula; reciprocal G definitions occur, and a calibration need not transfer across emission wavelength or bandpass changes. Verify positive finite corrected total intensity and inspect total fluorescence changes across the titration.
3. Fit an equilibrium model suited to the concentrations. The simple hyperbola uses the freely available partner concentration. When total tracer depletion matters, use the quadratic mass balance. When bound and free tracer brightness differ, fit or independently measure the intensity weighting. A direct-binding model needs an explicit extension for competition or heterogeneous stoichiometry. Establish whether labeling perturbs binding, using an appropriate untagged-ligand competition or independent comparison when available; otherwise scope the estimate to the tagged tracer.
4. Retain individual replicate curves, fit residuals, fitted endpoints, parameter bounds and uncertainty assumptions. Check that observations span both plateaus before interpreting a dissociation constant. Report unresolved G calibration, background or concentration metadata alongside the estimate.

## Additional decision checks

- For fit identifiability, alternatives and uncertainty, read [public source metadata](../../../../citations/by-skill/fluorescence-anisotropy-binding.md). Inspect dose/range coverage, residual structure and parameter sensitivity/profile before interpreting fitted parameters.

These checks preserve the original native/evidence scope.

## Bounded task handling

An incomplete concentration range can still support arithmetic QC, a model-qualified exploratory fit, or a profile/bound report in explicitly declared source units. State which plateau/range information is missing and whether Kd is constrained; do not turn incomplete saturation into either a precise affinity or a blanket refusal of the supplied-data review.

## Retained interpretation checks

Inspect dose/range coverage, residual structure and parameter sensitivity/profile before interpreting fitted parameters. An optimizer can terminate successfully while parameter pairs remain nearly indistinguishable over the observed range. Keep raw uncertainty sources and biological replication distinct from numerical fitting diagnostics.

## Historical qualification

Preserve technical versus biological replicate roles, source concentration units, blank channels and G calibration. A recomputed pooled fit must not erase a differently defined source estimate. Synthetic depletion/brightness controls cannot resolve missing experimental calibration or physical units.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/fluorescence-anisotropy-binding.md)
