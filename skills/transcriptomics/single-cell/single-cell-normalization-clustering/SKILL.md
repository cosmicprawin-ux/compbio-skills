---
name: single-cell-normalization-clustering
description: "Build auditable single-cell normalized representations and clusters while preserving counts, feature scope and stochastic settings."
---

# Single cell normalization clustering

Begin from a verified count object and existing QC decisions. Save the original sparse counts and feature identities before normalization, logarithms, residual transforms or filtering. Record which cells/features each resulting layer contains; a counts layer follows its object's feature slicing and is not automatically a full-original-feature archive.

Choose the transformation and highly-variable-feature method together: some methods expect raw counts while others expect normalized/log values. Pin the flavor, feature-selection scope, target library size and gene/mitochondrial filters. Keep visualization representations distinct from count-model inputs. Avoid whole-object copies or full dense conversion when a sparse or subset operation suffices.

Compute PCA and a neighbor graph with recorded features, components, distance, seed and graph settings; then record the clustering method, resolution and randomness. Inspect stability and marker/context support. Clusters are algorithmic partitions, not automatically cell types. A tidy UMAP or a larger cluster count is not biological validation.

Return count/normalized-layer provenance, retained-feature/cell masks, HVG/PCA/graph/cluster settings and versioned exports. Test value/identity conservation and reproducibility at the relevant boundary. Use the reference-annotation skill for labels and the integration skill before correcting batches.

Read [public source metadata](../../../../citations/by-skill/single-cell-normalization-clustering.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

Return per-layer feature/cell universes and all stochastic transformation/graph/cluster settings. Counts in a sliced object conserve the retained-feature universe; preserve the original full-feature archive separately. Native clustering mechanics do not turn six Leiden partitions into verified cell types.

## Normalization version boundary

Record a deliberate target_sum and zero-library policy with sparse/dense representation. Scanpy1.12.4 (2026-08-27) fixes inconsistent sparse/dense normalization for target_sum=None when zero-count cells are present. Do not treat a backend-dependent default total as biology; compare per-cell totals and preserved raw counts when migrating that path. Existing transformations and clustering qualification remain bound to their original inputs/version. [Official release notes](https://scanpy.scverse.org/en/1.12.x/release-notes/).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-normalization-clustering.md)
