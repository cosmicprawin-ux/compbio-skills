<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located paper decisions

These authored decision rules interpret the cited methods; they do not reproduce source text or establish biological performance.

## MD-B01

[Integrating Molecular Simulation and Experimental Data: A Bayesian/Maximum Entropy Reweighting Approach](../citations/by-skill/bayesian-ensemble-refinement.md) · DOI 10.1007/978-1-0716-0270-6_15

- Trigger: Refine a fixed or biased prior ensemble against averaged experimental measurements
- Action: Average forward-model observables over weights, use bias-corrected nonuniform priors for biased samples, and state Gaussian-error objective conventions and theta scaling.
- Assumptions: Samples/weights/observables correctly paired; likelihood and uncertainty model stated.
- Limits: Reweighting cannot generate unvisited structures; independent Gaussian errors are an assumption, not a property of all SAXS/NMR data.

## MD-B02

[Integrating Molecular Simulation and Experimental Data: A Bayesian/Maximum Entropy Reweighting Approach](../citations/by-skill/bayesian-ensemble-refinement.md) · DOI 10.1007/978-1-0716-0270-6_15

- Trigger: A tiny theta gives excellent training agreement
- Action: Inspect prior support, weight concentration, uncertainty/forward-model error and inconsistent/uninformative data; use reserved observables for model selection where feasible and preserve a separate final test if claimed.
- Assumptions: Independent information and recorded role of each observation.
- Limits: No universal theta/ESS cutoff; cross-validation data used to choose theta are not an untouched final test; good fit can coexist with wrong ensemble.

## MD-B03

[Integrating Molecular Simulation and Experimental Data: A Bayesian/Maximum Entropy Reweighting Approach](../citations/by-skill/bayesian-ensemble-refinement.md) · DOI 10.1007/978-1-0716-0270-6_15

- Trigger: Nuisance solvent/scale parameters are tuned separately to every frame
- Action: Record nuisance-parameter scope and prevent per-frame flexibility from absorbing ensemble disagreement; fix training-selected shared parameters for held-out evaluation.
- Assumptions: Correctly matched scattering data and forward model.
- Limits: Paper's ensemble-average Pepsi-SAXS parameter procedure is an example, not a universally optimal parameter-fitting strategy.
