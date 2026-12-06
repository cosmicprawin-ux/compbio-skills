---
name: qsar-applicability-calibration-review
description: "Audit separate fitting/calibration/test roles, finite-sample residual intervals and fit-only molecular similarity domains, with empirical coverage and exchangeability limits."
---

# Review QSAR applicability and interval calibration

1. Define the endpoint, chemical-state grain, scaffold/group rule and feature provenance. Keep fitting, calibration and evaluation records distinct by identity and declared group.
2. Fit the model and preprocessing on proper-fit data only. Use separate calibration labels to set residual intervals. Do not choose interval levels, domain thresholds or models based on the evaluation outcomes.
3. Declare the calibration unit. The tested workflow uses maximum absolute residual per scaffold group and the finite-sample order statistic ceil((m+1)*(1−alpha)); too few calibration groups can require an unbounded radius.
4. Record both sample coverage and all-members-of-group coverage, interval width and group counts. These are different quantities. Coverage guarantees require appropriate exchangeability assumptions; a chemical scaffold split does not establish them.
5. Compute domain/similarity diagnostics against proper-fit structures only, with pinned fingerprint settings. A nearest-neighbor score or a chosen threshold is a proxy, not a calibrated probability of prediction success.
6. Preserve predictions, membership, calibration scores and exclusions. Reuse of a public benchmark is not a fresh prospective/external test.
7. Scope conclusions to the measured endpoint and data conditions. Broad intervals, low similarity and unverified distribution assumptions should remain visible in the assessment.

Freeze proper-fit/calibration/evaluation roles and group/array lengths. Define residual aggregation, quantile/radius, coverage denominator and fit-only similarity recipe before final evaluation. A fit-similarity diagnostic is not a probability of correctness; bookkeeping does not establish exchangeability or prospective accuracy.

[Runtime, fixed roles and empirical results](../../../../references/guide-d01e22692c9665c2.md) records the solubility profile.

## Applying the evidence to the requested task

When comparing uncertainty methods, assess error ranking, calibration and dispersion/interval width together under the declared random, scaffold, temporal or chemistry holdout. A constant uncertainty can look calibrated on average while failing to rank errors; point RMSE alone cannot select an uncertainty method.

Report calibration curves with bin support, error-ranking behavior, interval width/dispersion, and in-domain versus target-shift outcomes.

For conformal classification, retain empty, singleton and multi-label sets in coverage denominators and report set size. Both-label binary sets cover but are nonspecific; empty sets never cover. Classwise conformal p-values need not sum to one and are not class posterior probabilities. State the eligible population and exchangeability assumptions.

For shift-aware weighting, state stable P(Y|X), support, source/destination feature pools, estimator/bandwidth, calibration labels and weight concentration. Allow test-feature transduction only when declared; never fit on test labels. Record whether weights are exact or estimated and whether destination mass has calibration support; report empirical classwise coverage and set size on protected assessment.

Estimated KDE weighting and the classification-only CoDrug study do not give unconditional finite-sample guarantees or automatically validate regression.

A frozen-prediction audit can calculate coverage, widths and fit-only similarities without refitting. Scope the receipt to the inspected arrays; a new model benchmark is a separate task.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/qsar-applicability-calibration-review.md)
