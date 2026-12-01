---
name: experimental-ensemble-backcalculation
description: "Back-calculate ensemble NMR and SAXS observables with experiment-matched averaging, nuisance parameters, uncertainty and held-out validation."
---

Use when comparing a conformational ensemble with measured solution observables. Produce an observable matrix, experimental pairing table, residual report and a held-out validation table before interpreting structural populations.

Require coordinates with atom/residue mapping, frame lineage and prior weights; experimental construct/sequence, conditions, units, uncertainty, censoring and source; and the chosen forward model/version. Reject unmatched constructs, missing uncertainty assumptions, boolean/nonfinite values, whitespace identifiers, and empty provenance dictionaries. Frames from one simulation or generator are computational samples, not additional experimental labels.

1. Define the experimental averaging operator per observable. Average calculated intensities I(q) frame by frame for SAXS, keeping q units, solvent/background and concentration effects explicit; the intensity of an average structure is a different quantity. For an appropriate fast-exchange NOE distance approximation, average r^-6 then take the inverse sixth root; do not average distances first. State when the approximation is unsuitable. Chemical shifts/J couplings require a named predictor and atom assignment; RDCs require alignment treatment. Do not treat all NMR measurements as linear coordinate averages.
2. Compute a frame-by-observable matrix with deterministic mapping and recorded failures. Preserve missing entries as missing, then define the usable frame/observable subset before fitting. Quantify forward-model error separately from instrumental error when support exists; do not add arbitrary independent noise to correlated q points or residues.
3. Fit nuisance parameters such as SAXS scale/background on training data only. Record allowed bounds, units and identifiability. Cross-validate whole experimental curves, measurements or orthogonal modalities when splitting adjacent q points would leak strongly correlated information. Keep untouched data for final evaluation; label reused data as fitted rather than validation.
4. Report prior and posterior residuals with experimental and forward-model uncertainty, plus sample support, weight-concentration diagnostics and block-aware uncertainty when the ensemble is correlated. For normalized posterior weights, report Kish ESS as 1/sum(w_i^2). Report exp(-KL(w||w_prior)) separately as a relative-entropy diagnostic; its literal entropy-effective frame-fraction interpretation requires a uniform prior. Neither statistic turns correlated frames into independent experiments.
5. Inspect systematic residuals, aggregation/interparticle scattering, hydration-model sensitivity and assignment ambiguity. A lower training chi-square alone cannot establish a better physical ensemble. If required observables lie outside the sampled support, stop the population interpretation and identify the missing conformations/forward-model limits.

Return the matrix and operator definitions, matched experimental table, fitted nuisance parameters, calibration/validation roles, residuals and failure list. This skill does not run MD, choose a universal SAXS engine or establish kinetics from structure order.

Read [public source metadata](../../../../citations/by-skill/experimental-ensemble-backcalculation.md) for the exact local passages and limits.

## Bounded task handling

If uncertainty or a forward model is unavailable, a bounded construct/atom mapping or supplied-matrix inventory may still be returned. Label unweighted descriptive residuals as descriptive when appropriate; withhold likelihood/chi-square significance, inferred populations or predictive validation that requires the missing uncertainty/model assumptions.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/experimental-ensemble-backcalculation.md)
