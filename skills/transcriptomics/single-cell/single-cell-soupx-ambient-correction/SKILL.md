---
name: single-cell-soupx-ambient-correction
description: "Estimate and review ambient RNA contamination in droplet single-cell RNA-seq with SoupX, capture-level background provenance, strict feature and barcode alignment, and correction controls."
---

# SoupX ambient RNA correction

Use when reviewing or correcting ambient RNA in droplet-based single-cell RNA-seq. Route general intake, doublets, clustering and differential expression to their separate skills. This workflow qualifies SoupX computational functions, not a universal recommendation to correct every dataset.

## Inputs and readiness

1. Declare organism, feature namespace, capture/channel, raw unfiltered droplets, called-cell matrix, and barcode mapping. A donor-condition sample identifier is not proof of a capture identifier. Do not pool unrelated captures to invent background.
2. Require finite nonnegative integer UMI counts, unique nonempty feature and barcode identifiers, matching gene rows, and called cells contained in the raw droplets. Keep an immutable raw layer.
3. If only a precomputed background profile is available, record its origin, feature universe, total background counts and droplet-range rule. Do not claim raw-droplet re-estimation or use filtered cells as empty droplets.
4. Require complete finite nonnegative profile counts and proportions; proportions sum to one. Align by exact feature key, never row position. A partial profile can silently create missing rows in upstream helpers.
5. Align metadata and cluster labels to target barcodes explicitly, allowing extra metadata only by a declared keyed subset. Sorted membership equivalence does not establish correct row order.

## Procedure

Use a release-pinned SoupChannel with raw droplets and cells when available. The default background estimator uses droplets with total UMI strictly greater than zero and strictly less than 100; endpoints are excluded. Check sufficient background and gene coverage for this experiment; that range is a declared starting choice, not a universal threshold.

Provide biologically defensible preliminary clusters. Review marker specificity and background abundance before autoEstCont. It assumes multiple distinct cell populations with informative markers. A homogeneous channel can produce unreliable or high estimates. Stop to review warnings rather than forcing acceptance or lowering filters to obtain a preferred answer.

For every supplied rho, require numeric finite values in [0,1]. Reject booleans, negative or >1 values, and incomplete named barcode vectors. A scalar is an explicit channel-wide assumption. Inspect estimates, marker support, uncertainty and residual background patterns; an estimate is not known truth.

Run subtraction correction with the declared clustering. Preserve floating estimates when roundToInt=False. If integer stochastic rounding is required downstream, specify the algorithm and seed and retain the fractional estimates. Do not relabel corrected estimates as measured raw UMIs.

Export the corrected sparse matrix plus feature/barcode order, rho and profile, parameters, source hashes and original counts. Require unchanged dimensions/IDs, finite nonnegative outputs, and no per-entry increase under this subtraction path. Check a zero-rho identity control and independently reconstruct a small background profile. These controls establish mechanics; count reduction does not establish improved annotation or biological signal.

## Qualified example and limits

Keep raw droplets, filtered cells, background profile, gene/barcode maps and keyed external metadata distinct. A missing raw-droplet source cannot be replaced by inventing a new ambient estimate. Preserve supplied versus estimated contamination assumptions, fractional corrected counts and exact output identities. Nonrepresentative toy/fixed-rho checks are not contamination truth or downstream biological gain. Verify actual package/namespace capabilities separately from sourcing isolated functions; this package supplies none.

## Interpretation and escalation

Report raw-background availability, capture lineage, gene coverage, rho assumptions, preservation checks and biological questions left open. Stop for missing/ambiguous capture lineage, empty background, incomplete features or metadata, invalid rho, unsuitable homogeneous samples or unexplained correction warnings. Do not substitute CellBender/DecontX output without a separately qualified method and input contract.

Read [public source metadata](../../../../citations/by-skill/single-cell-soupx-ambient-correction.md), [public source metadata](../../../../citations/by-skill/single-cell-soupx-ambient-correction.md) and [portable execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/transcriptomics/execute-soupx-ambient-correction/SKILL.md). Scientific decisions stay here; environment paths and scheduling belong to execution/site profiles.

## Practical result and retained limits

For the PBMC case explicitly state that raw droplets were discarded: the retained profile can support its declared correction, but cannot be presented as newly estimated background. Keep the nonrepresentative toy reconstruction as a separate function control. Hand off raw counts, fractional corrected estimates, exact feature/barcode order, rho/profile and flags without calling reduced counts measured raw UMIs or demonstrated biological improvement. The unmodified sourced computational R functions do not qualify the full package namespace. The retained source notes report conflicting GPL declarations; no blanket redistribution license is resolved here.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-soupx-ambient-correction.md)
