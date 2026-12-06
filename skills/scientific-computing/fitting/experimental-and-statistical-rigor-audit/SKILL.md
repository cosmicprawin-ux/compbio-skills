---
name: experimental-and-statistical-rigor-audit
description: "Audit computational biology experiments and benchmarks for data leakage, homology-clustered splits, multiple-testing corrections, negative/ablation controls and statistical power."
---

# Experimental and Statistical Rigor Audit

Audit study designs, machine-learning benchmarks, and hypothesis tests for data leakage, pseudoreplication, multiplicity inflation, missing controls, and underpowered claims before interpreting results.

## Decision Procedure & Commands

1. **Freeze the independent biological unit and split boundary before modeling:** Identify whether rows share wild-type proteins, homologous families, donors, cell lines, or time-correlated trajectory frames. Fit every scaler, imputer, feature selector, and hyperparameter search **strictly inside training folds**—never on the pooled dataset.
2. **Enforce leakage-free clustering and multiplicity corrections programmatically:**

```python
import numpy as np
from scipy.stats import norm
from statsmodels.stats.multitest import multipletests

# Multiple-testing correction across ALL tested hypotheses (never subset p-values first!):
pvals = np.asarray(raw_pvals, float)
rej_bh, padj_bh, _, _ = multipletests(pvals, alpha=0.05, method="fdr_bh")      # Benjamini-Hochberg FDR
rej_bonf, padj_bonf, _, _ = multipletests(pvals, alpha=0.05, method="bonferroni")  # strict FWER

# Quick two-sample power / minimum sample-size sanity check (Cohen's d, two-sided alpha=0.05, power=0.80):
def min_n_per_arm(cohen_d: float, alpha: float = 0.05, power: float = 0.80) -> int:
    z_a = norm.ppf(1.0 - alpha / 2.0)
    z_b = norm.ppf(power)
    return int(np.ceil(2.0 * ((z_a + z_b) / cohen_d) ** 2))
# Example: medium effect d=0.5 -> n >= 64/arm; large effect d=0.8 -> n >= 26/arm; small d=0.2 -> n >= 393/arm
```

3. **Require matched negative, positive, and ablation controls:** Include a label-permutation or random-split negative control (verifying no silent target leakage), a simple domain baseline (linear/ridge, length/composition, or physics score), and single-component ablations evaluated on identical splits, seeds, and budgets.

## Sanity Ranges & Worked Checks

| Rigor Gate | Expected Standard | Red Flag / Failure Mode |
| --- | --- | --- |
| Protein / ligand ML split | Sequence identity `<= 25–30%` (`MMseqs2`) or Murcko scaffold / temporal split | Random row split leaks homologous proteins/analogs and inflates `r` by `+0.15–0.30` |
| Replicate independence | Donors, animals, or independent MD replicas (`>= 3` per arm) | Testing single cells or adjacent MD frames as independent replicates (`pseudoreplication`) |
| Multiplicity denominator | Exact count `M` of **all** tested genes/features/endpoints | Running BH FDR only on pre-filtered "interesting" hits invalidates error control |
| Statistical power (`d=0.5`, `80%`) | `n >= 64` per arm (`d=0.8` -> `n >= 26`; `d=1.5` -> `n >= 8`) | Claiming equivalence ("no effect") from `n = 3` with wide CIs conflates absence of evidence with null |
| Effect size + uncertainty | Report point estimate, `95% CI`, and `p`/`padj` together | Reporting `p < 0.001` without effect magnitude or biological relevance |

## Stop / Reject Conditions

- **Reject** any benchmark where normalization, PCA, feature selection, or hyperparameter tuning saw test-set labels or sequences before evaluation.
- **Reject** selective reporting of only the best seed, best metric, or post-hoc subgroup without disclosing total trials and multiplicity adjustment.
- **Stop** if a model beats a random baseline only when homologous proteins or shared chemical scaffolds appear in both train and test.

## Acceptance Output

Return independent-unit declaration, split clustering tool/cutoff, preprocessing isolation confirmation, multiplicity method and tested denominator `M`, control/ablation comparison table (effect size + `95% CI`), power caveat, and unresolved confounders.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/experimental-and-statistical-rigor-audit.md)
