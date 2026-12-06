---
name: protein-candidate-uncertainty-calibration
description: "Use when evaluating uncertainty from protein sequence-function predictors before selecting variants or interpreting prediction intervals."
---

# Calibrate Uncertainty for Protein Candidate Selection

Evaluate and calibrate prediction intervals from protein sequence–function models using split conformal prediction, strict split isolation, and fixed-budget retrospective selection controls.

## Decision Procedure & Commands

1. **Declare objective and isolate splits:** Separate domain-wide prediction improvement from top-candidate acquisition. Record protein background, variant map, assay endpoint/direction/units, and strictly disjoint **train / calibration / test** splits (keep calibration independent from fitting and never touch test labels during scaling).
2. **Keep uncertainty quantities distinct:** Never conflate residual SD, predictive variance, ensemble spread, and standard error of the mean. Check finite numeric arrays, reject booleans, and preserve censored/missing labels.
3. **Compute exact finite-sample split-conformal quantile (`k = ceil((n_cal + 1) * (1 - alpha))`):**

```python
import math, numpy as np

def split_conformal_threshold(y_cal: np.ndarray, yhat_cal: np.ndarray, alpha: float) -> tuple[int, float]:
    scores = np.sort(np.abs(np.asarray(y_cal, float) - np.asarray(yhat_cal, float)))
    n_cal = len(scores)
    k = math.ceil((n_cal + 1) * (1.0 - alpha))       # 1-based order statistic (NOT floor, NOT n_cal * (1 - alpha)!)
    if k > n_cal:
        return k, math.inf                           # unbounded score -> +inf threshold; DO NOT clamp to scores[-1]!
    return k, float(scores[k - 1])                   # 0-based Python index is k - 1
# Interval for new prediction yhat_new: [yhat_new - q_hat, yhat_new + q_hat]
```

4. **Evaluate calibration and selection separately:** Compare error–uncertainty ranking (Spearman/AUROC), empirical coverage, interval width, and NLL per landscape and deployment shift (sequence-identity/position split). For candidate selection, run fixed-budget retrospective loops comparing random, greedy, and UQ-aware acquisition with matched initial pools and seeds.

## Sanity Ranges & Worked Checks

| Worked Split-Conformal Case | Calculation (`k = ceil((n_cal + 1)(1 - alpha))`) | Exact Result & Pitfall |
| --- | --- | --- |
| `n_cal = 19, alpha = 0.10` (`90%` target) | `k = ceil(20 * 0.90) = ceil(18.0) = 18` | `q_hat = scores[17]` (18th smallest `|y - yhat|`) |
| `n_cal = 9, alpha = 0.05` (`95%` target) | `k = ceil(10 * 0.95) = ceil(9.5) = 10 > 9` | **`q_hat = +inf`** (never silently clamp to `scores[-1]`!) |
| `n_cal = 99, alpha = 0.05` (`95%` target) | `k = ceil(100 * 0.95) = ceil(95.0) = 95` | `q_hat = scores[94]` (valid finite threshold) |
| Coverage interpretation | Marginal: `P(Y_{n+1} in C(X_{n+1})) >= 1 - alpha` under exchangeability | NOT a per-sequence conditional guarantee; breaks under shift/adaptive selection |
| High coverage + huge width | E.g., `96%` coverage spanning 80% of assay range | Uninformative intervals; always report width alongside coverage |

## Stop / Reject Conditions

- **Reject** computing split conformal via naive `np.quantile(scores, 1 - alpha)` without the `(n_cal + 1) / n_cal` finite-sample factor or silently clamping `k > n_cal` to `max(scores)`.
- **Reject** claiming marginal conformal guarantees under non-exchangeable family/position shifts or adaptive active-learning rounds without weighted/shift-aware corrections.
- **Stop** before assuming an accurate ensemble is well-calibrated or that one UQ method wins universally across FLIP/protein landscapes.

## Acceptance Output

Return split identities, score definition, `(n_cal, alpha, k, q_hat)` receipt, per-split `(RMSE/MAE, empirical coverage, mean width, uncertainty-error Spearman)`, retrospective loop curves if selection was requested, and exchangeability limits. See [conformal proof (§1.1, Appendix D)](https://arxiv.org/abs/2107.07511) and [source-located decisions](../../../../references/guide-1d607a1bc433b451.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-candidate-uncertainty-calibration.md)
