---
name: membrane-permeation-pmf-interpretation
description: "Convert converged membrane PMFs and local diffusivities into conditional permeability estimates and compare matched experimental endpoints."
---

Use for passive membrane transport PMFs, local diffusivity analysis, and reconciling simulations with Pe/Papp assays. This extends membrane setup into transport inference and dimensional validation.

## Inputs and outputs
Require molecular microstate, bilayer composition/phase, temperature, concentration regime, reaction coordinate definition/orientation, PMF units and bulk reference, bias/window trajectories or summaries, sampling diagnostics and local diffusivity with dimensions. Experimental records need endpoint, log base/units, assay membrane, pH/direction, unstirred layer and recovery/efflux conditions where known. Output a referenced PMF, resistance integrand, permeability units/uncertainty, coordinate sensitivity and matched comparison table.

For the one-dimensional inhomogeneous solubility-diffusion model, use P^(-1)=integral exp[(G(z)-G_bulk)/(R*T)]/D(z) dz over the declared membrane interval when G is a molar free energy. State the dilute passive-transport, steady-state diffusion and coordinate-reduction assumptions. Use the same physical coordinate and length units for the PMF, diffusivity and integration measure; a normalized or reparameterized path needs the corresponding transformations. The model does not automatically represent active transport, changing protonation or an unmatched experimental barrier.

## Stop and checks
Reject missing bulk reference, nonpositive diffusivity, nonmonotonic grids, boolean/nonfinite conditions and unsupported pooling. Flat PMF must give P=D/L and doubling D must double P. A common shift of G and G_bulk must preserve P; 1 nm/ps = 10^5 cm/s. These controls test synthetic transport arithmetic, not native permeation dynamics or agreement with measured permeability.

## Evidence and execution

See [public source metadata](../../../../citations/by-skill/membrane-permeation-pmf-interpretation.md) and the exact paragraph/hash locators in [public source metadata](../../../../citations/by-skill/membrane-permeation-pmf-interpretation.md). Source retrieval limitations are part of the evidence.

Source materials and tools retain their own rights.

## Optional restrained-diffusion interpretation

For a harmonically restrained positional-fluctuation estimator, check its local approximation: the restraint must dominate the underlying PMF over the sampled neighborhood. With the unnormalized positional covariance C_r(t)=<delta r(0) delta r(t)>, the cited estimator is D(r)=var(r)^2 / integral_0^infinity C_r(t) dt; using a normalized correlation requires the corresponding variance convention. Record physical sampling intervals and verify covariance decay/integral stability. A persistent slow tail or a fitted decay that merely forces a finite integral leaves a model-dependent estimate. The paper's particular restraint, fitting function and integration threshold are examples, not universal settings.

If using an orientational/path coordinate, keep PMF, projection and diffusivity in that same coordinate; the paper projects restrained fluctuations onto the local MFEP tangent. A z-only D cannot silently become path diffusivity. Slow orientational/heterogeneous membrane dynamics can invalidate a simple reduction even when an integral is finite. These source-supported diagnostics add no local-D implementation or native permeation qualification.

[Primary-source version, exact locators and limits](../../../../references/guide-e43b84cd84131210.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/membrane-permeation-pmf-interpretation.md)
