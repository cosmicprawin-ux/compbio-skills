---
name: scientific-fit-identifiability
description: "Use for nonlinear scientific fits where optimizer success must be separated from parameter information."
---

# Check numerical fits and identifiability

Specify the target claim: parameter estimate, constrained combination, interpolation, or prediction under a stated perturbation. Record forward model, observation identity/units, parameterization, bounds, initializations, residual definition and weights/noise model. Validate finite inputs and physical domains. Retain biological/experimental replicate identities; rows are not automatically independent replicates.

Check numerical correctness separately from parameter information. Compare analytic and finite-difference derivatives at representative interior points where relevant; record coordinates, step and tolerance. Transform derivatives consistently with log-positive parameters and weighted residuals. Agreement checks implementation, not interval coverage, model adequacy or biological validity. The inherited Michaelis-Menten helper returns predictions and derivatives with respect to log(Vmax), log(Km) for unweighted residuals; it is not a general fitter.

Inspect residual structure and sensitivity to initialization, bounds and weighting. Assess practical parameter information through scaled/weighted Jacobian sensitivities, profiles, or competing parameter sets as appropriate. Record scaling and tested domain because singular values/numerical rank depend on them. A local Jacobian at one optimum does not alone prove global structural identifiability. Interpret correlations, boundary estimates and local covariance accordingly. Use profiles, resampling that respects replication, or other justified uncertainty methods when needed for the claim; do not require every diagnostic for a simple numerical check.

Separate constrained combinations from individual parameters. Unsaturated Michaelis-Menten data may constrain Vmax/Km while leaving Vmax and Km weakly constrained. Convergence and small residuals do not establish both parameters. Conversely, weak parameter identifiability need not invalidate a stable prediction or bounded qualitative conclusion.

For a prediction claim, propagate plausible parameter sets fitting the observations into the exact requested concentration, boundary/initial condition or intervention regime. Report observed-range fit and prediction spread with an acceptance criterion and rationale. Label spread by its construction: a few alternative fits demonstrate sensitivity, not a calibrated confidence interval. Distinguish measurement noise, biological variability, parameter uncertainty and model-form uncertainty. Agreement within the observed range or one calibrated vector does not identify an untested regime.

Return input/settings provenance, diagnostics/units, supported parameters/combinations/predictions, uncertainty assumptions, accepted/rejected artifacts and missing prerequisites. A parameter can remain unidentified while the requested limited check is complete.

Read [source decisions and limits](../../../../references/guide-5e6c7b767b9c7bec.md) and [public source metadata](../../../../citations/by-skill/scientific-fit-identifiability.md) for bounded read scope. Keep prior qualification and evidence attached to their exact source version; the current instruction file alone cannot establish a comparison with its earlier version.

Execution and site details remain separate: [public source metadata](../../../../citations/by-skill/scientific-fit-identifiability.md) · [public source metadata](../../../../citations/by-skill/scientific-fit-identifiability.md). This grants no installation or execution authorization.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/scientific-fit-identifiability.md)
