---
name: single-cell-real-batch-integration
description: "Validate real-data batch integration against uncorrected embeddings while checking biological conservation, overlap, confounding and identity provenance."
---

# Real-data batch integration review

Use when batch integration is scientifically justified. State the biological comparison, nuisance variables, batch/assay and donor identities, feature/representation origin and what output is needed. Do not integrate merely because multiple datasets exist.

Check batch-by-biological-state overlap and design estimability. Perfect aliasing cannot be resolved by attractive embedding mixing. Partial overlap can provide anchors, but missing cell populations must not be manufactured to force uniform global mixing. Donors and cell lines are not automatically interchangeable technical batches.

Preserve the uncorrected representation, source row-to-cell mapping, all sample metadata and original counts where available. Identify whether PCs are supplied or newly computed. A PC-only illustrative case does not qualify count normalization, original PCA reconstruction or count preservation.

Inspect actual object dimensions, orientation, cell identities, state/batch support and convergence under the selected implementation/version; documentation sizes do not override actual keyed data. An absent mixed-state/batch anchor can make biological versus batch effects unidentifiable. A valid PC inspection/export remains reportable without claiming integration, monotonic convergence, an optimum or count-level DE. Improved mixing in one task cannot establish new-tissue/rare-state accuracy, and cells are not donor replicates.

Evaluate both biological conservation and batch removal. When cell types occur in different proportions, assess mixing within supported types and report composition expectations. Source-label neighbor purity and silhouette are contextual checks, not external accuracy. Label-informed tuning and independent evaluation must be separated. Do not select solely on the prettiest UMAP or strongest global batch mixing.

Use original counts with a suitable donor-aware model for DE; corrected embeddings are not count observations. A new real study still needs suitable batch metadata, protected biology, independent labels where used and dataset-specific sensitivity checks.

Read [public source metadata](../../../../citations/by-skill/single-cell-real-batch-integration.md) and the [portable execution skill](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/transcriptomics/execute-single-cell-real-batch-integration/SKILL.md) when running the method.

## Practical result and retained limits

## Harmony implementation boundary

Retain harmonypy0.0.10 as the qualified historical recipe. A migration to2.x is a distinct backend and parameter choice:2.0.0 changes lamb from fixed1 to automatic estimation and changes convergence defaults.2.0.2 fixes the rewritten multicovariate ridge correction and stopping when the objective increases. Pin lambda, tolerances, seed, covariates and backend; compare keyed corrected PCs and biological-conservation diagnostics before transferring old evidence. Upstream speed/fidelity reports are not local validation. [Official releases](https://github.com/slowkow/harmonypy/releases).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-real-batch-integration.md)
