---
name: md-replica-uncertainty
description: "Quantify uncertainty across independent MD replicas using per-replica summary statistics, autocorrelation-aware block averaging, hierarchical bootstrap and between-vs-within variance checks."
---

# MD Replica Uncertainty and Error Propagation

Estimate defensible statistical uncertainty for MD observables by treating **independent trajectories (replicas)**—never time-correlated snapshots—as the primary statistical unit, combined with block-averaging and Student-t / bootstrap intervals.

## Decision Procedure & Commands

1. **Verify genuine replica independence first:** Independent replicas must start with distinct random velocity seeds (ideally also independently solvated/relaxed or distinct starting conformations)—concatenated sequential segments of ONE trajectory are NOT independent replicas!
2. **Compute per-replica means after matched burn-in, then quantify across-replica uncertainty (Student-t CI + hierarchical bootstrap):**

```python
import numpy as np
from scipy.stats import t as student_t

# replica_traces: list of R >= 3 1D arrays (each already trimmed by burn-in t0):
rep_means = np.array([float(np.mean(tr)) for tr in replica_traces])
R = len(rep_means)
grand_mean = float(np.mean(rep_means))
sem = float(np.std(rep_means, ddof=1) / np.sqrt(R))          # uses R - 1 degrees of freedom!
t_crit = float(student_t.ppf(0.975, df=R - 1))               # e.g., R=3 -> t=4.303; R=5 -> t=2.776!
ci95 = (grand_mean - t_crit * sem, grand_mean + t_crit * sem)

# Between-replica SD vs within-replica SD check (detects trapped replicas!):
within_sd = float(np.mean([np.std(tr, ddof=1) for tr in replica_traces]))
between_sd = float(np.std(rep_means, ddof=1))
print(f"R={R}, mean={grand_mean:.3f} ± {sem:.3f} (SEM), 95%CI=[{ci95[0]:.3f}, {ci95[1]:.3f}], between/within={between_sd/max(within_sd,1e-9):.2f}")
```

3. **Distinguish statistical precision from systematic force-field error:** Tight replica `SEM` means replicas agreed closely from the chosen starting structure—it does NOT rule out shared starting-basin bias or force-field error. For small `R = 3`, remember `t_{0.975, df=2} = 4.303`, NOT `1.96`!

## Sanity Ranges & Worked Checks

| Check / Quantity | Sound Statistical Standard | Common Error / Pitfall |
| --- | --- | --- |
| Minimum independent replicas (`R`) | `R >= 3` (`R = 5` preferred for quantitative comparisons) | `R = 1` cannot detect trapped conformational states |
| Critical `t` for `95% CI` | `R=3 -> t=4.303`; `R=5 -> t=2.776`; `R=10 -> t=2.262` | Using `1.96 * SEM` at `R=3` understates `95% CI` width by `2.2x`! |
| `between_SD / within_SD` | `<< 1` indicates replicas sample the same ensemble | `between_SD > within_SD` proves replicas are trapped in distinct basins |
| Pooled frame SE (`SD/sqrt(N)`) | **Never use** on correlated MD frames! | `10,000` frames at `10 ps` stride can have `Neff < 20` (`>20x` error understatement) |
| Two-condition comparison (WT vs Mut) | Welch t-test / permutation test on **replica means** (`R_wt` vs `R_mut`) | Running t-test on `10,000` pooled frames yields fake `p < 1e-100`! |

## Stop / Reject Conditions

- **Reject** computing p-values or error bars from pooled raw trajectory frames (`N_frames`) instead of independent replicas (`R`) or converged decorrelated blocks (`Neff`).
- **Reject** treating sequential continuation parts (`prod_part1`, `prod_part2`, `prod_part3`) as 3 independent replicas.
- **Stop** when `between_SD >> within_SD` across replicas—diagnose slow conformational/hydration heterogeneity instead of reporting a misleading pooled average.

## Acceptance Output

Return replica count `R` and initialization provenance, burn-in window `t0`, per-replica means/SDs, grand mean, `SEM`, exact `df = R - 1` `95% CI`, `between_SD / within_SD` ratio, and explicit force-field vs sampling distinction.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-replica-uncertainty.md)
