---
name: plm-evaluation-and-ensembles
description: "Audit protein-model prediction tables and ensemble statistics with matched row keys, explicit weighting and metric provenance."
---

# Evaluation and ensembles

1. Match sequence/variant identities and label semantics across ensemble members and evaluation records.
2. Recalculate the stated member aggregation and metrics from the saved prediction table, including missing data and per-protein aggregation rules.
3. Keep seed variation, predictive uncertainty and assay uncertainty distinct. Review split independence and leakage using the existing benchmark audit skill when a new comparison is requested.

## Practical reference

Read [Metric and ensemble definitions](../../../../references/guide-aef5fbd89a265eac.md) for concrete definitions, checks and examples.

The archive replay recovered a three-member mean and the primary RMSE, MAE and correlation over 2489 rows. A separate test_rmse field differed by 0.2918 and retained its unresolved aggregation provenance.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

## Additional decision checks

- For evaluation leakage and score calibration, read [public source metadata](../../../../citations/by-skill/plm-evaluation-and-ensembles.md). Separate exact duplicates, homology/family groups, assay dependencies, retrieval prompts and possible pretraining exposure.

Average aligned member predictions before computing aggregate error when that is the declared ensemble; mean member RMSE is a different quantity. Report global versus per-protein correlations separately, handle constant groups explicitly and preserve exclusions. Resample independent proteins/groups when relevant; seed spread alone is not calibrated predictive or assay uncertainty. Return keyed predictions, weighting/missingness rules, metric definitions and the unresolved test_rmse provenance.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-evaluation-and-ensembles.md)
