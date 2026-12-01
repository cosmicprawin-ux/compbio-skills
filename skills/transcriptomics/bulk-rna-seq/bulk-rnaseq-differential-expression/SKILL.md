---
name: bulk-rnaseq-differential-expression
description: "Fit and review bulk RNA-seq differential-expression models with explicit contrasts, biological units, tested genes and uncertainty."
---

# Models contrasts effects and FDR
Start from a count-intake and study-design audit. Define the biological estimand, numerator/denominator, population, covariates, independent units and exclusion policy before looking at significant genes.

1. Construct and inspect the design matrix, named factor levels and explicit contrast. Require finite values, full column rank, estimable contrast and residual degrees of freedom. A donor term belongs only to verified repeated samples; batch adjustment cannot separate perfectly aliased biology and technical factors. Do not invent independence or pairing to repair a design.
2. Pick a version-compatible workflow. The tested reference here is edgeR 4.6.3 / limma 3.64.3: DGEList, design-aware filterByExpr, recomputed library sizes, TMM factors, robust dispersion/QL fitting, then glmQLFTest with an explicit contrast. Record exact arguments; newer manual defaults can differ. TMM adjusts effective library sizes under composition assumptions; inspect sample composition, library size and sample structure rather than assuming normalization repairs the experiment. Relative library normalization cannot establish absolute global RNA output per cell: a widespread same-direction shift can require an independent scaling reference such as appropriately designed spike-ins.
3. limma-voom is a documented alternative using mean–variance observation weights on log-counts, followed by linear modeling. DESeq2 is documented here but not installed or natively tested; use its supported count/tximport route, design, contrasts and shrinkage procedure only in a compatible environment. These choices are alternatives, not methods to cherry-pick until a preferred result appears.
4. Preserve the complete tested table, filtering mask, normalization, model object, contrast and session. State log2 fold-change direction, uncertainty/statistic and method-specific interpretation. Do not present QL F as a confidence interval. Missing P/adjusted P values remain missing with a method-specific reason; never replace them with zero.
5. Report effect size with multiplicity-adjusted evidence and tested-universe size. BH FDR is not a per-gene probability of truth or biological importance. A significance test against zero plus an ad hoc fold-change cutoff does not test a nonzero effect threshold; use a documented threshold-testing procedure such as glmTreat when that is the actual question.
6. Check contrast reversal (logFC changes sign, two-sided P values unchanged), BH adjustment arithmetic and key-based sample ordering. Assess low counts, influential/outlier samples and model diagnostics. These checks establish implementation consistency, not biological accuracy, guaranteed FDR control or causal target validation.

Bind the actual biological units, sample design, baseline/contrast direction, model rank and residual degrees of freedom. A small worked fit cannot establish study power or equivalence to a different published analysis.

Return the complete tested result table, filtering mask, native model/session, contrast and diagnostics. An empty discovery set remains a valid result with its tested universe; native fit completion and BH arithmetic do not establish causal genes or adequate biological power.

## Count-model version boundary

Keep the edgeR4.6.3/limma3.64.3 result tied to its original arguments. Before adopting newer edgeR, inspect version-matched dispersion and smoothing behavior: 4.10.0 NEWS (2026-04-28) changes preset-dispersion capping and reuse of trended dispersions for glmQLFit(legacy=FALSE), while4.8 changed smoothing defaults. The5.0.0 NEWS entry (2026-11-25) moves voomLmFit from edgeR to limma and changes catch-family import/offset options. Record explicit settings and compare fitted dispersions and the keyed effect table; a new NEWS entry does not qualify a rerun. DESeq2 remains a supported alternative with its own count/import/design contract. [Official edgeR NEWS](https://bioconductor.org/packages/release/bioc/news/edgeR/NEWS).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-differential-expression.md)
