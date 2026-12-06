---
name: cellgemma-single-cell-perturbation
description: "Run and audit Google DeepMind CellGemma (Apache 2.0 Gemma 4 E4B) single-cell perturbation predictions with gene-vocabulary checks, negative controls and OOD cell-type caveats."
---

# CellGemma Single-Cell Perturbation Prediction

Use Google DeepMind's **CellGemma** (`google/cellgemma-e4b`, **Apache 2.0** open weights built on Gemma 4 E4B with a dedicated ~20,000 whole-human-gene vocabulary) to predict single-cell transcriptional responses to drugs, CRISPR edits, or cytokines while enforcing strict baselines and out-of-distribution (OOD) controls.

## Decision Procedure & Commands

1. **Verify species, gene-symbol namespace, and vocabulary coverage first:** CellGemma encodes human genes as dedicated single tokens (~20,000 HGNC symbols). Map input AnnData `var_names` to official current HGNC symbols (never feed raw Ensembl IDs or mouse symbols without explicit orthology/mapping checks) and log the exact fraction of expressed genes covered by the model vocabulary.
2. **Preserve baseline control cells and evaluate against simple perturbation baselines:** Every perturbation benchmark MUST compare CellGemma predictions against **(a) unperturbed control mean** and **(b) mean perturbation effect across training cell types** (additive/linear shift baseline), evaluated on **held-out cell types or held-out drugs** (never random cell splits!).

```python
import anndata as ad, numpy as np
from scipy.stats import pearsonr

# Pre-flight AnnData contract before CellGemma inference/evaluation:
adata = ad.read_h5ad("perturbation_cohort.h5ad")
assert "counts" in adata.layers or adata.X.min() >= 0
# Check gene-symbol overlap with CellGemma's ~20k human gene vocabulary:
# vocab_genes = set(tokenizer.get_vocab().keys())
# cov = len(set(adata.var_names) & vocab_genes) / len(adata.var_names)

# Evaluate predicted delta expression (pred_pert - ctrl_mean) vs observed delta (obs_pert - ctrl_mean):
delta_obs = obs_pert_mean - ctrl_mean
delta_pred = pred_pert_mean - ctrl_mean
# Measure on top-20/top-50 differentially expressed genes AND full shared transcriptome (avoid high baseline correlation!):
r_delta_all = float(pearsonr(delta_obs, delta_pred)[0])
r_delta_de  = float(pearsonr(delta_obs[top_de_idx], delta_pred[top_de_idx])[0])
print(f"delta_r_all={r_delta_all:.3f}, delta_r_topDE={r_delta_de:.3f}")
```

3. **Distinguish raw expression correlation from perturbation-delta accuracy:** Raw post-perturbation gene expression correlates `r > 0.90` even for a trivial "predict unperturbed control" baseline! Always score **change from control (`Δ = pert - ctrl`)** on top differentially expressed genes and check directional accuracy (`sign(Δ_pred) == sign(Δ_obs)`).

## Sanity Ranges & Worked Checks

| Metric / Check | Meaningful Standard | Classic Perturbation Trap |
| --- | --- | --- |
| Primary accuracy metric | Pearson/Spearman `r(Δ_obs, Δ_pred)` on **delta from control** (`top-20/50 DE` + all genes) | Reporting raw `r(obs_pert, pred_pert) ≈ 0.95` is meaningless (control alone gets ~0.94!) |
| Mandatory baselines | Unperturbed control (`Δ = 0`) + training-set mean perturbation shift (`linear additive`) | Complex models often underperform simple linear shift on unseen cell types |
| Split design | Hold out entire **cell types**, **donors**, or **unseen drugs/genes** | Random cell splits leak identical donor+drug profiles across train/test |
| Gene symbol coverage | `>= 85–90%` of expressed HVGs mapped to exact HGNC tokens in CellGemma vocab | Feeding Ensembl IDs (`ENSG...`) breaks dedicated gene-token lookup silently |
| Species & modality scope | Human scRNA-seq (`Apache 2.0` weights) | Mouse/non-human or unseen chemical scaffolds are out-of-distribution |

## Stop / Reject Conditions

- **Reject** claiming strong perturbation prediction solely from raw expression correlation (`r(obs, pred)`) without reporting delta-from-control (`r(Δ_obs, Δ_pred)`) against control and additive-shift baselines.
- **Reject** feeding unmapped Ensembl IDs, mouse gene symbols, or z-scored matrices where non-negative rank/count ordering is expected.
- **Stop** before extrapolating unseen-drug or unseen-cell-type CellGemma predictions into wet-lab efficacy claims without experimental follow-up.

## Acceptance Output

Return CellGemma checkpoint revision (`Apache 2.0`), HGNC gene-vocabulary coverage %, held-out split axis (cell type / donor / perturbation), delta-from-control metrics (`r_delta_all`, `r_delta_topDE`, directional sign accuracy) alongside control and additive baselines, and OOD caveats.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/cellgemma-single-cell-perturbation.md)
