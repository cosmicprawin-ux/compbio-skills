---
name: single-cell-differential-state
description: "Analyze within-cell-type condition effects using biological replication, explicit paired designs, tested-feature universes and FDR interpretation."
---

# Single-Cell Differential State Analysis (Donor-Aware Pseudobulk)

Test within-cell-type condition effects by aggregating raw counts per genuine biological replicate (donor/sample), enforcing design rank and minimum cell support, and declaring local vs global FDR multiplicity explicitly.

## Decision Procedure & Commands

1. **Preserve biological replicate unit (never test individual cells as independent replicates):** Aggregate raw integer counts (`adata.layers["counts"]`) by `(donor_id, condition, cell_type)`. Random cell splits or shuffled donor IDs do NOT create biological replicates (`pseudoreplication` severely inflates false positives).
2. **Distinguish eligible groups, low-cell-count exclusions, and absent cell types:** Never zero-fill a missing `(donor, cell_type)` pseudobulk profile (absent cell type = missing sample, not zero expression). Individual zero gene counts inside an observed eligible pseudobulk remain valid counts.
3. **Construct keyed pseudobulk matrices and run replicate-aware count testing (`edgeR` / `DESeq2`):**

```python
import numpy as np, pandas as pd

# Aggregate raw sparse counts per (donor_id, condition) for one cell_type with explicit min_cells gate:
min_cells = 20  # operational threshold; report sensitivity and exact n_cells per donor!
sub = adata[adata.obs["cell_type"] == target_ct]
counts_raw = sub.layers["counts"]
pb_cols, pb_meta = {}, []
for (donor, cond), idx in sub.obs.groupby(["donor_id", "condition"], observed=True).indices.items():
    n_cells = len(idx)
    if n_cells < min_cells:
        continue  # log excluded (donor, cond, n_cells) explicitly in receipt!
    key = f"{donor}__{cond}"
    pb_cols[key] = np.asarray(counts_raw[idx].sum(axis=0)).ravel()
    pb_meta.append({"sample_id": key, "donor_id": donor, "condition": cond, "n_cells": n_cells})
pb_counts = pd.DataFrame(pb_cols, index=sub.var_names)  # verify pb_counts.sum() == retained raw sum
pb_meta_df = pd.DataFrame(pb_meta).set_index("sample_id").loc[pb_counts.columns]
```

4. **Check design rank, pairing, and multiplicity family:** Align columns to `pb_meta_df` by exact key, recount retained donors per condition (and complete pairs for `~ donor_id + condition`), and explicitly state whether BH FDR is adjusted **within each cell type** (local) or **across all tested gene × cell-type pairs** (global).

## Sanity Ranges & Worked Checks

| Check / Concept | Expected Contract | Failure / Confounder |
| --- | --- | --- |
| Independent unit | Biological replicate (`donor_id` / animal / batch), typically `>= 3` per arm | Cell-level Wilcoxon / t-test yields massive FDR inflation (`pseudoreplication`) |
| Count conservation | `pb_counts.values.sum() == raw_retained_counts.sum()` | Floating-point or normalized inputs break NB count models |
| Minimum cell support | Commonly `>= 10–20` cells/donor/type (record exact threshold & exclusions) | Zero-filling missing donors invents fake zero expression |
| Design matrix rank | Full column rank after excluding low-support donors | Condition-biased cell loss can break pairing or alias covariates |
| Multiplicity family | Explicitly declare within-cell-type vs global gene×cell-type BH FDR | Local FDR `< 0.05` across 20 cell types does NOT control global FDR at `0.05` |

## Stop / Reject Conditions

- **Reject** cell-level differential expression tests (`sc.tl.rank_genes_groups` across pooled donor cells) for cross-condition biological inference when biological replicates exist.
- **Reject** zero-filling an entire donor–cell-type pseudobulk column when that donor had `0` cells of that type.
- **Stop** if exclusions reduce one condition arm to `< 2` biological replicates or make the paired design rank-deficient.

## Acceptance Output

Return donor–condition–cell-type `n_cells` table (eligible, excluded, absent), count-conservation check, exact count model (`edgeR`/`DESeq2`) and design formula/rank, tested-gene denominator, declared local vs global FDR family, and complete result table preserving `NA`s. See [paper decisions and limits](../../../../references/guide-20314eb7c5f9bd1f.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-differential-state.md)
