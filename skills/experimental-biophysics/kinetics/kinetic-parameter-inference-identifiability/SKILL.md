---
name: kinetic-parameter-inference-identifiability
description: "Use when fitting enzyme progress curves or auditing whether mechanistic kinetic parameters can be identified from measurements."
---

# Mechanistic kinetic inference and identifiability

Specify reaction network, rate law, compartments, initial states, observation function, measurement uncertainty and parameter units. State assumptions such as single substrate, irreversible depletion, no inhibition and constant active enzyme. A good fit under these assumptions does not validate them.

Use a forward solver with recorded tolerances, conservation/positivity checks and increasing time axes. Define residuals consistently with the observation/noise model; scale by known uncertainties when appropriate. Enforce physically meaningful bounds or transformations. Run multiple starts and inspect residual patterns, optimizer termination and boundary fits.

Check structural confounding before interpreting parameters. If only Vmax=kcat times active-enzyme concentration enters the measured trajectory, the two factors are not separately identifiable without external information. Local Jacobian rank/SVD is a diagnostic, not a global proof. Assess parameter correlations, profile likelihood with reoptimization, and uncertainty sensitivity to noise/initial conditions; a finite Hessian is not sufficient evidence of identifiability.

Use multiple substrate/enzymatic initial conditions or a justified independent measurement to address ambiguity. Withhold separate kcat estimates if active enzyme is unknown. Compare alternative kinetic models on held-out conditions and check whether the parameter remains stable across admissible models.

Separate synthetic parameter recovery from biological estimates. Return actual data, equations, units, fit settings, uncertainty/identifiability and confounding assumptions. Successful integration/least squares alone does not establish experimental inference or another native package capability.

## Evidence and qualification

Read [public source metadata](../../../../citations/by-skill/kinetic-parameter-inference-identifiability.md) for captured references and tool-specific limits. Local checks are recorded in the separate execution profile; native numerical controls do not establish model accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/kinetic-parameter-inference-identifiability.md)
