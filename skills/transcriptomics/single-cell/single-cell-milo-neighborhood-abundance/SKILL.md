---
name: single-cell-milo-neighborhood-abundance
description: "Test single-cell graph neighborhood abundance using donor-aware Milo designs, independent count reconstruction, correct exposure definitions, contrast checks and spatial FDR."
---

# Milo donor-aware neighborhood abundance

Use for sample-replicated differential graph-neighborhood occupancy. Distinguish it from within-cell-type gene expression, absolute cell abundance and a simple cell-type fraction comparison. Cells are observations used to count neighborhoods; donors or independently sampled biological units provide replication.

## Design and input gates

Record raw cell counts, source curation, sample/capture/donor/condition keys, paired or independent design, QC and exclusions before inspecting results. Require one unambiguous donor and condition per sample; repeated cells do not create extra sample units. Verify complete paired sets where a paired model is intended, design rank, residual degrees of freedom and absence of condition/batch aliasing.

Describe the sampling denominator. Equalizing cells per donor-condition changes the question and removes original total-cell differences. Relative captured-cell occupancy cannot establish absolute tissue abundance. A derived sample identifier is not original capture provenance.

Build a declared expression representation and graph with feature selection, normalization, PCA, neighbor count and seed recorded. Protect biological signal without using outcome-selected embeddings. Inspect graph topology and sensitivity for a real inference study; one graph validates mechanics only.

## Native workflow

1. Normalize/log-transform for representation while keeping integer raw counts separate. In the example select 1,000 HVGs, 30 PCs, 20 neighbors, seed 31.
2. Define representative overlapping neighborhoods with make_nhoods(prop=0.1,seed=31). Do not assume the index cell belongs to its own neighborhood; connectivity diagonal handling can exclude it.
3. Count cells per sample in each neighborhood. Reconstruct independently as membership-transpose multiplied by a cell-by-sample indicator matrix. Match sample and neighborhood keys exactly.
4. Export captured cells per sample AND overlapping neighborhood membership totals. The qualified MiloPy implementation uses the latter for edgeR library sizes, not the number of captured cells. Overlapping neighborhoods cause cells to contribute repeatedly.
5. Fit the prespecified donor+condition model, with explicit condition ordering and contrast. The pinned native implementation uses TMM normalization, dispersion estimation, robust edgeR quasi-likelihood fitting and a last-coefficient test if no contrast is supplied. Verify the actual last coefficient; do not infer it from a file name. It only removes zero samples/neighborhoods and does not use filterByExpr.
6. Retain native DGEList, fitted design, counts, library sizes, norm factors, coefficients and result tables. Require finite tests and meaningful residual replication. Reversing only the condition baseline should reverse log fold changes and preserve P values to numerical tolerance.
7. Use the native spatial FDR as a graph-weighted correction. In this pin the weight is inverse kth-neighbor distance; infinite weights from zero distances are replaced by zero. Independently reproduce the cumulative weighted correction. Reject invalid/negative distances, all-zero or undefined cumulative weights. Ordinary BH is a separate comparison, even if the count below a threshold coincides.

## Interpretation

Significant neighborhoods identify a change in graph occupancy conditional on the design, sampling and representation. IFN-induced transcriptional states can shift neighborhoods without changing stable cell-type abundance. Correlated overlapping tests and technical artifacts need review. A low spatial FDR is not predictive accuracy, effect stability, power or causal target evidence.

Preserve primary neighborhood/count objects and verified sample/coefficient maps; generated generic row/column names cannot be assigned biological identities by sorting. Distinguish captured cells per sample from overlapping neighborhood-membership exposure and report uncovered cells/multiple memberships. Algebraic design residual df and neighborhood-specific adjusted fit df are different. Keep baseline/contrast direction, spatial FDR and ordinary BH definitions distinct even if a threshold count agrees. Graph occupancy with paired donor design is not absolute abundance or causal stable-cell-type evidence.

## Version and scope

This recipe qualifies pinned MiloPy 0.1.1 source plus edgeR 4.6.3. Its upstream README points to maintained Pertpy and warns that MiloPy will be archived. Preserve the pin for reproduction, and qualify a migration separately before recommending it for a new full analysis. Current miloR documentation provides conceptual guidance; native miloR or Pertpy execution was not tested here.

Deliver the frozen graph, neighborhood/sample matrix, sample covariates, native fit/design, exposure definitions, spatial and ordinary corrections, reverse control and exclusions. State unknown capture lineage, balanced subsampling, limited donor count, missing graph/power sensitivity and no absolute or causal claim.

Read [public source metadata](../../../../citations/by-skill/single-cell-milo-neighborhood-abundance.md), [public source metadata](../../../../citations/by-skill/single-cell-milo-neighborhood-abundance.md) and [portable execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/transcriptomics/execute-milo-neighborhood-abundance/SKILL.md). Stop for ambiguous sample mapping, incomplete pairs, no residual replication, zero exposure or invalid graph weights.

## Practical result and retained limits

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-milo-neighborhood-abundance.md)
