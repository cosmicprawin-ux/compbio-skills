---
name: single-cell-perturbation-evaluation
description: "Evaluate single-cell perturbation predictions against matched simple baselines using biological-replicate, perturbation and context holdouts without leakage."
---

# Single-cell perturbation prediction evaluation

Use to design or audit an evaluation of genetic or chemical perturbation response. Establish the prediction task and simple baselines before considering scGPT, Geneformer, CPA or GEARS. The two saved 2025 benchmark papers address complementary settings: one finds no improvement over its simple baselines in its tested genetic tasks; the broader benchmark assesses multiple context and perturbation scenarios. Neither supplies a universal winner. The scPerturBench author README (commit `cd09ce6a18834aa1d0e84bf442351e2338188c90`, last README change 22 October 2026) withdraws the affected CPA genetic-perturbation results: prediction used test cells as input, and a subsequent revision overwrote the observed test cells before ground-truth extraction. Exclude those scores from model rankings; the authors removed CPA from four genetic summary files and a corrected rerun remained pending in that snapshot. This correction is separate from the CPA implementation caveat in the simple-linear-baseline paper.

## Required inputs

Require counts/expression layers and preprocessing provenance; perturbation identity, guide/drug identity, intended and measured target when available; dose, duration, multiplicity, control type; cell type, donor, biological replicate and batch; QC, guide assignment and perturbation efficiency. Record feature universe, source study, pretraining/fine-tuning/evaluation overlap and the proposed generalization axis. Empty dictionaries and whitespace identifiers do not establish a matched control or disjoint split.

## Workflow

1. Specify whether the test is a new replicate, new donor/cell type, unseen perturbation, new combination, dose/time interpolation or true context transfer. Fix input availability at prediction time. A method trained on components of a combination is solving a different task from a method given no component responses.
2. Split by the required independent units before any learned normalization, feature selection or tuning. Keep cells from a biological replicate together. For held-out-donor/context claims hold the donor/context out; for unseen perturbations hold the perturbation identity out. Track shared public studies, duplicated cells and pretraining overlap separately; unknown pretraining overlap remains a limitation.
3. Fit matched no-change/control-mean, training mean-delta, additive component and suitable regularized linear baselines, using training data only. State which baseline is available for each task. Match measured covariates, feature sets, data access and tuning budgets across methods; do not give a model test controls while denying them to a baseline.
4. Treat scGPT and Geneformer as model families with task-specific interfaces, vocabulary and checkpoint contracts. A pretrained embedding is not automatically a counterfactual predictor. CPA models perturbations/covariates; GEARS models genetic perturbation responses with graph priors and training requirements. The saved GEARS documentation cautions that single-gene-only training does not reliably predict combinations. Pin model/code/checkpoint provenance and license before any future execution. No weights are downloaded here.
5. Compare replicate-aggregated predictions and measured outcomes using absolute error and delta-to-control error/correlation. Report gene universe, expression scale and per-perturbation distributions. Choose highly expressed or DE evaluation genes using training/design rules, not a test-derived favorable subset. Correlation of near-zero deltas is undefined or unstable, not evidence of success.
6. Assess cell composition and within-cell-state responses separately; shifts in pooled means can arise without any within-type change. Report heterogeneity, guide efficiency, confounding, missing context, uncertainty and perturbations with inadequate independent replication. Bootstrap independent replicates or experiments rather than individual cells for study-level precision.
7. Keep a protected test set and record tuning decisions. Report all prespecified metrics and relevant failed/negative cases. A simple baseline outperforming a complex model is a useful result; model size or pretraining scale is not accuracy evidence.

## Outputs and checks

Produce a task/split contract; data-lineage and overlap audit; baseline and model availability matrix; held-out metrics with uncertainty and per-perturbation results; and limitations. Small NumPy illustrative case show no-change, mean-delta and additive predictions with known toy outcomes and reject replicate/donor overlap. They do not benchmark real single-cell data, train foundation models or establish superiority.

## Boundaries

No task-independent model ranking is supported. Technical replicates, cells, shared guides and reused public data do not create independent biological evidence. Predicting a transcriptome does not establish mechanism, organismal phenotype, clinical response or causal target validity. Missing controls, labels or expression context must remain missing.

## Saved references

- [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md).
- [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md).
- [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md).
- [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md).
- [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md).
- [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md).
- [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md).

Source-derived claims and exact passage locators are in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md). Implementation interpretation is separated in [public source metadata](../../../../citations/by-skill/single-cell-perturbation-evaluation.md). The [execution profile](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/cellular-system-controls/SKILL.md) documents the limited checks.

## Practical result and retained limits

The actually inspected benchmark passages support a task-specific negative result and a separate broad multi-scenario benchmark, not a universal model ranking. Preserve no-change, training-mean-delta and component-additive baselines with the information available at prediction time. The saved GEARS README cautions that single-gene-only training does not reliably predict combinations; component availability is part of the task. Return task/split/lineage and baseline availability with replicate-aggregated absolute/delta metrics, undefined near-zero correlations, failed cases and unresolved pretraining overlap.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-perturbation-evaluation.md)
