---
name: bulk-rnaseq-differential-expression
description: "Fit and review bulk RNA-seq differential-expression models with explicit contrasts, biological units, tested genes and uncertainty."
---

# Bulk RNA-seq Differential Expression Modeling

Fit and audit bulk RNA-seq count models (`edgeR`, `limma-voom`, or `DESeq2`) with full-rank design matrices, explicit contrasts, preserved tested universes, and disciplined FDR/effect-size interpretation.

## Decision Procedure & Commands

1. **Freeze biological estimand and design matrix before inspecting genes:** Define numerator/denominator contrast, independent biological replicates (add a donor term ONLY for verified repeated measures; batch adjustment cannot rescue perfectly aliased batch/condition), covariates, and filtering policy. Verify full column rank and residual degrees of freedom (`df > 0`).
2. **Choose ONE version-pinned count workflow** (do not cherry-pick across `edgeR`, `limma-voom`, and `DESeq2` until preferred genes appear):

```r
# edgeR quasi-likelihood (pin version; note edgeR 4.8/4.10/5.0 dispersion & voomLmFit changes):
library(edgeR)
y <- DGEList(counts = raw_counts, samples = meta)
keep <- filterByExpr(y, design = design)
y <- calcNormFactors(y[keep, , keep.lib.sizes = FALSE], method = "TMM")
y <- estimateDisp(y, design, robust = TRUE)
fit <- glmQLFit(y, design, robust = TRUE)
res <- topTags(glmQLFTest(fit, contrast = contrast_vec), n = Inf, sort.by = "none")$table
# DESeq2 alternative (with shrinkage):
# dds <- DESeq(DESeqDataSetFromMatrix(raw_counts, meta, design = ~ batch + condition))
# res <- lfcShrink(dds, coef = "condition_treated_vs_ctrl", type = "apeglm")
```

3. **Run algebraic and diagnostic controls:** Confirm contrast reversal flips `log2FC` sign with identical two-sided `P`-values, verify sample-column key alignment against metadata, check MDS/PCA/BCV/dispersion plots for outliers, and keep missing `P`/`padj` values as `NA` (never replace `NA` with `0`).
4. **Check version boundaries (through 2026-11-29):** Record exact R/Bioconductor versions ([edgeR NEWS](https://bioconductor.org/packages/release/bioc/news/edgeR/NEWS): `edgeR 4.8/4.10` updated dispersion capping/smoothing defaults for `glmQLFit(legacy=FALSE)`; `edgeR 5.0.0` moved `voomLmFit` to `limma`).

## Sanity Ranges & Worked Checks

| Check / Concept | Expected Contract | Common Pitfall |
| --- | --- | --- |
| Raw count input | Unnormalized integer counts (or `tximport` length offsets) | Passing TPM/FPKM/log-CPM into `DESeq2` or `edgeR` invalidates NB variance |
| Design matrix rank | `qr(design)$rank == ncol(design)` and `ncol(counts) > ncol(design)` | Confounded batch/condition drops columns silently |
| Contrast reversal | `logFC(B vs A) == -logFC(A vs B)`, identical `PValue` | Sign mismatch flips up- vs down-regulated biology |
| Threshold testing (`|logFC| > δ`) | Use `glmTreat(fit, lfc=δ)` or `DESeq2::results(lfcThreshold=δ)` | Post-hoc `|logFC| > 1 & FDR < 0.05` does NOT test a nonzero null |
| BH `FDR` / `padj` | Expected false-discovery proportion across tested set | NOT a per-gene posterior probability of truth or biological importance |
| Global RNA shift | Relative normalization (TMM/median-of-ratios) assumes most genes unchanged | Widespread unidirectional transcription shift requires spike-in scaling |

## Stop / Reject Conditions

- **Reject** feeding TPM/FPKM or pre-normalized matrices into negative-binomial count models (`edgeR`/`DESeq2`).
- **Reject** replacing `NA` adjusted p-values (from independent filtering or outlier flags) with `0` or omitting the total tested-gene denominator (`nrow(res)`).
- **Stop** if batch and condition are completely confounded or if technical lanes were treated as independent biological replicates (`pseudoreplication`).

## Acceptance Output

Return R/Bioconductor `sessionInfo()`, design formula/rank/df, explicit contrast direction, filtering mask (`n_input -> n_tested`), normalization method, complete keyed result table (preserving `NA`s), contrast-reversal check, and power/causal limits (an empty discovery set is a valid outcome).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-differential-expression.md)
