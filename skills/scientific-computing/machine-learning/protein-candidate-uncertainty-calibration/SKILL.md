---
name: protein-candidate-uncertainty-calibration
description: "Use when evaluating uncertainty from protein sequence-function predictors before selecting variants or interpreting prediction intervals."
---

# Calibrate uncertainty for protein candidate selection

Define whether the goal is improving prediction over a target domain or finding high-performing candidates; these are different acquisition objectives. Record protein background, sequence/variant mapping, assay endpoint and score direction, units, replicate processing and training/calibration/test identities.

Keep standard deviation, variance, ensemble spread and confidence in the mean distinct. Check finite numeric predictions and labels, reject boolean values, and preserve censored or missing observations. A numerical uncertainty output is not calibrated confidence. Quantify prediction error, interval coverage and width, likelihood-based metrics with the declared observation model, and ranking of uncertainty versus error. Compare by protein/assay and deployment shift; high coverage from uninformatively wide intervals is not sufficient.

Keep calibration data independent from model fitting and final testing. Fit transforms and post-hoc scaling without final-test labels. A split-conformal procedure requires its stated exchangeability assumptions; adaptive selection and family/distribution shift can invalidate ordinary marginal coverage guarantees. For ordinary split conformal with absolute residual scores, use the one-based order statistic k = ceil((n_cal + 1)(1 - alpha)) at requested miscoverage alpha. If k exceeds n_cal, report that the standard unbounded-score construction gives an infinite threshold rather than silently clamping to the largest finite residual. Record the score, order statistic and calibration count. Do not interpret marginal conformal coverage as a guarantee for each individual sequence. See the [finite-sample construction and coverage proof](https://arxiv.org/abs/2107.07511), sections1.1 and AppendixD.

Evaluate selection usefulness with fixed-budget retrospective loops as well as static calibration metrics. Include random, greedy prediction-only and uncertainty-aware selection with identical initial samples, eligible pools, seeds and total evaluation budgets. Report learning or optimization curves using the correct objective; uncertainty calibration alone does not establish an acquisition benefit.

Return a calibration report and a qualified selection decision. The captured protein-UQ study found no universal method across landscapes/splits/metrics. Local numerical controls test metric arithmetic and rejection behavior, not measured protein uncertainty or generalization.

## References and qualification

Read [public source metadata](../../../../citations/by-skill/protein-candidate-uncertainty-calibration.md) for the captured versions, source-specific cautions and validation scope. Runtime reproduction belongs in the separate execution package.

Paper-specific provenance and bounded interpretation: [source-located decisions](../../../../references/guide-1d607a1bc433b451.md). documented context remains limited to the original operation and dataset.

Within each protein landscape and deployment split, compare uncertainty–residual ranking, calibration, interval coverage and width separately; preserve missing/infeasible task–model combinations. An accurate ensemble can remain poorly calibrated. The published FLIP eight-task result does not establish a universal UQ winner or new candidate-selection benefit. Return the calibration audit and an objective-specific conditional selection assessment.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-candidate-uncertainty-calibration.md)
