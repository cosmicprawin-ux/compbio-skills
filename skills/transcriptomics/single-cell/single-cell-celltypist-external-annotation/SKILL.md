---
name: single-cell-celltypist-external-annotation
description: "Annotate single-cell expression with a fixed external CellTypist reference while checking species, feature coverage, normalization, reference provenance, uncertainty and training overlap."
---

# Fixed external atlas annotation

Use for external-reference cell annotation with a fixed pretrained CellTypist model. Keep reference choice and biological interpretation separate from runtime setup. A model trained on an atlas is a compact reference; this is not whole-atlas ingestion or proof of independent evaluation.

## Reference and query gates

Record species, tissue, assay, disease/state, gene namespace and the requested label granularity. Read the model metadata and taxonomy before selecting it. Immune_All_High means a coarser hierarchy than Immune_All_Low; High is not higher accuracy. Unsupported cell types cannot be recovered by a forced best match.

Pin the exact local model bytes, source URL, model version/date, package/scaler versions, features and classes. Use only trusted model origins: loading a pickle executes serialized content. Do not automatically update models or download every atlas. Keep the model fixed during query evaluation and do not train on the evaluation labels.

Determine reference training studies/donors and overlap with the query. A separately downloaded pretrained model is external to this run, but external provenance alone does not prove independent training data. If donor/study overlap is unresolved, leave external biological accuracy unmeasured. Record supplied query labels as provenance/context rather than adjudicated truth.

Require finite raw nonnegative counts with explicit count provenance and unique aligned genes/barcodes. Keep original counts. For this human model require declared Homo sapiens. Ortholog mapping, gene-symbol ambiguity, duplicates or species transfer require a separate explicit policy; do not silently rename collisions.

## Normalization and annotation

Normalize across all available query genes to 10,000 counts per cell, then log1p, before model feature matching. Do not normalize only the intersection with the model, which changes its expected scale. Verify every row by summing expm1 values; checking the first row alone is insufficient. Reject NaNs, negative values, wrong state, zero libraries or malformed identifiers.

Report shared/model features, the missing model genes and an explicit suitability threshold. The local 50% coverage floor is an operational refusal gate, not a validated accuracy threshold. Check marker/lineage-specific losses as well as the headline fraction. High coverage does not prove correct taxonomy or calibration.

Pass the absolute local model path, mode and majority-voting choice explicitly. Here best match and prob match at p_thres=0.5 run independently with majority_voting=False. Best match always chooses an available class; prob match can give no class or multiple classes. Do not treat the threshold as calibrated novelty detection.

Retain decision scores, independent sigmoid scores, original model classes, both label modes, warnings and model/hash provenance. CellTypist sigmoid outputs in this path are not softmax probabilities; row sums need not equal one and scores are not calibrated biological posterior probabilities. Never renormalize them silently.

Verify feature ordering, stored scaler and classifier compatibility. In the qualified path, scale matched genes with stored means/scales, clip only values above 10, multiply by matching fixed coefficients and add intercepts. Independent score reproduction checks software compatibility, not training quality. Preserve any version warnings and avoid shared dependency upgrades to silence them.

## Qualified example

Normalize the declared all-available-gene universe before selecting model features, and preserve immutable counts/cell-gene keys plus missing/reference coverage. Bind model/scaler/class identities and inspect serialization/runtime compatibility independently of a quiet warning capture. Distinguish raw decision scores, independent sigmoids, forced best-match labels and probability-match unassigned/multi-label outcomes; sigmoid rows are not automatically a class-normalized distribution and must not be silently softmax-normalized. Numerical score agreement does not establish taxonomy accuracy, unknown-cell sensitivity or general pickle compatibility.

Model metadata identify 20 tissues and 18 studies, not a complete training/query donor audit. Query taxonomy differs from model taxonomy. Label cross-tabs are contextual only. Plausible-looking labels and model disagreement are prompts for marker and context review, not an accuracy metric.

## Output and boundaries

Deliver annotated expression with immutable count layer, both native label modes, raw scores, feature coverage and missing-feature list, model metadata/hash, normalization universe, uncertainty and overlap limits. Review biologically implausible predictions and condition/state effects before reuse. Do not use these labels as independent ground truth for training or downstream benchmarks.

Read [public source metadata](../../../../citations/by-skill/single-cell-celltypist-external-annotation.md), [public source metadata](../../../../citations/by-skill/single-cell-celltypist-external-annotation.md) and [portable execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/transcriptomics/execute-celltypist-external-annotation/SKILL.md). This skill does not qualify new model training, cross-species mapping, majority voting, atlas integration or reference-independent discovery.

## Practical result and retained limits

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-celltypist-external-annotation.md)
