---
name: sequential-protein-learning-replay
description: "Use when benchmarking active learning or Bayesian optimization on measured sequence-function landscapes or comparing sequential selection policies."
---

# Replay sequential protein selection without future-label leakage

Audit the evaluation grain before replay: sequence on a particular background, assay and condition, with measurement/replicate lineage. Count raw rows, usable distinct candidates and independent proteins/assays after missing-label, censoring, quality and overlap filters. Record the eligible universe, assay normalization, score direction and source version. A large number of variants from one protein is not a large number of independent protein tasks.

Separate observed training labels, eligible unobserved candidates, calibration data where required, and sealed external/test groups. The selector receives observed labels and permitted candidate features only. The evaluator/oracle may reveal a queried measured outcome after the batch is frozen; future, test or placeholder labels cannot enter model fitting, calibration, hyperparameter choice or policy selection. The separately selected replay implementation needs an explicit selector/oracle interface that preserves these data roles. A logical interface alone supplies no security isolation.

A complete measured landscape supports a specified finite-pool retrospective replay. An adaptively collected campaign usually does not reveal outcomes for unmeasured alternatives and cannot establish counterfactual performance over its full design space. The archived ALDE table has396 distinct five-site combinations from one ParPgb background, sampled from a nominal20^5 space; product-isomer columns are not replicate measurements. Use it for provenance/lineage checks here, not as a complete landscape oracle.

Compare policies using shared initial observations, protected data roles, equal total budgets and matched seeds. Include random and greedy baselines, alongside any uncertainty-aware policy. Define whether success is best observed value, hit discovery, regret on a genuinely known finite universe, or predictive improvement on an untouched test. Do not compute regret from production placeholders or unknown outcomes. Preserve failed assays and incomplete batches in the budget/availability ledger.

Aggregate uncertainty at the appropriate independent unit: seeds quantify algorithm variability within a fixed landscape, not cross-protein generalization. Report per-landscape results and selection bias. The local nine-run comparison uses analytic synthetic labels and fixed-kernel sklearn GPs; it is not evidence that a policy improves real protein engineering or reproduces published ALDE results.

## References and qualification

Read [public source metadata](../../../../citations/by-skill/sequential-protein-learning-replay.md) for the captured versions, source-specific cautions and validation scope. Runtime reproduction belongs in the separate execution package.

## Practical result and retained limits

The retained ParPgb campaign has 396 distinct five-site combinations on one background, not complete coverage of the nominal 20^5 space. Keep product-isomer columns as different endpoints, not replicate labels or missing-outcome substitutes. Return the eligible measured universe and missing/censored/excluded ledger, shared initial batches, frozen query history, total cost and per-landscape results. Report unavailable counterfactual regret explicitly; retrospective replay requires measured queried outcomes. UQ passages actually inspected at derived-text lines 7,15,47 support task-dependent uncertainty and matched random/greedy comparisons.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/sequential-protein-learning-replay.md)
