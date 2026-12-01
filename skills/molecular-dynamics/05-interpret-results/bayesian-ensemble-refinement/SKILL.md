---
name: bayesian-ensemble-refinement
description: "Refine experimental ensembles with fixed-sample BME or replica metainference using prior-support, likelihood and independent-observable checks."
---

# Refine experimental ensembles

Use for fixed-sample BME reweighting or replica-based PLUMED metainference after experimental/forward-model pairing is established. Keep fitting, model-selection and final-test roles explicit; neither procedure automatically preserves unbiased physical time.

Require frame/sample/condition identities, finite frame-by-observable calculations, measured values with units, positive experimental/forward-model uncertainties or justified covariance, and normalized nonnegative prior probabilities. Reject booleans, missing pairs, empty provenance and silently imputed observables. For biased samples obtain appropriate equilibrium prior weights first; uniform weights are not automatic. A frame with zero prior mass cannot gain support through reweighting.

Average each forward-model observable over frames; a nonlinear observable of a mean structure is a different quantity. With independent Gaussian errors state the objective chi-square/2 + theta D_KL(w||p), w>=0, sum(w)=1 and real positive theta. This is equivalent to the chapter's (m/2)chi-square_reduced - theta SREL. Confusing reduced and unreduced chi-square rescales theta. Correlated observations require a justified likelihood/covariance.

Inspect accessible support before trusting an optimizer. A one-dimensional min/max test is necessary but multivariate convex-hull support is stricter. Scan a scientifically useful theta range, inspecting residual/relative-entropy tradeoffs and weight concentration. Tiny theta or excellent training agreement can reflect deficient sampling/force field, erroneous or underestimated data/forward-model error, or noninformative observations; best residual alone does not identify the true ensemble.

Choose theta/model parameters using reserved measurements or a justified selection rule; preserve a further untouched test if claiming final validation. Fit scale/offset and shared SAXS nuisance parameters within their declared fitting scope and keep training-selected values fixed for held-out evaluation. Per-frame nuisance tuning can absorb structural differences. Compare independent trajectories/blocks and forward-model choices where practical. Report D_KL, phi=exp(-D_KL(w||p)) and Kish ESS=1/sum(w_i^2) separately. For a uniform prior, phi is the entropy-effective fraction of frames; with a nonuniform prior it is a relative-entropy diagnostic, not generally a literal fraction of the supplied frames. Neither quantity counts independent physical samples, and no universal acceptance cutoff follows.

For PLUMED metainference retain likelihood/noise model, replica count and prior, sigma ranges and sampling, finite-replica averaging error versus experimental/model noise, scale/offset and restart state. Biased replica averages require correct bias/reweighting semantics. Monitor sampling and noise/scale identifiability; flexible noise can conceal deficient ensembles. This is a coordinate/noise sampling method, distinct from post-hoc fixed-sample BME.

Return original frame IDs, prior/fitted weights, objective/optimization diagnostics, support failures, theta/nuisance/model choices, uncertainty and independent-observable results with conditional interpretation. Synthetic MaxEnt controls establish arithmetic only; the retained native BME receipt identifies pinned code. PLUMED has not been executed here; biological accuracy requires independent evidence.

[Source-located decisions](../../../../references/guide-4314c8c81cbec904.md) · [public source metadata](../../../../citations/by-skill/bayesian-ensemble-refinement.md)

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bayesian-ensemble-refinement.md)
