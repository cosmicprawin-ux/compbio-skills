---
name: single-cell-normalization-clustering
description: "Build auditable single-cell normalized representations and clusters while preserving counts, feature scope and stochastic settings."
---

# Single-Cell Normalization, PCA, and Clustering

Build reproducible single-cell representations in Scanpy/AnnData while preserving raw sparse counts, matching HVG/transform expectations, and distinguishing algorithmic clusters from validated cell types.

## Decision Procedure & Commands

1. **Preserve full-feature raw counts before any transform or subsetting:** Store integer counts in `adata.layers["counts"]` (and archive the full unsliced object separately—slicing `adata[:, hvgs]` also slices `adata.layers["counts"]`). Keep sparse matrices (`scipy.sparse.csr_matrix`); avoid `.toarray()` on full matrices.
2. **Match HVG flavor to matrix scale and pin `target_sum` explicitly:** `flavor="seurat_v3"` requires **raw counts** (`layer="counts"`), whereas `flavor="seurat"` expects **log-normalized** expression. Pin `target_sum` explicitly (e.g., `1e4`); note [Scanpy 1.12.4](https://scanpy.scverse.org/en/1.12.x/release-notes/) fixed sparse-vs-dense inconsistencies when `target_sum=None` with zero-count cells.
3. **Run pinned Scanpy normalization, HVG, PCA, neighbor graph, and Leiden clustering:**

```python
import scanpy as sc

adata.layers["counts"] = adata.X.copy()                      # preserve raw sparse counts first
sc.pp.normalize_total(adata, target_sum=1e4)                 # explicit target_sum; avoid backend-dependent None
sc.pp.log1p(adata)
sc.pp.highly_variable_genes(adata, n_top_genes=2000, flavor="seurat_v3", layer="counts")
sc.tl.pca(adata, n_comps=50, mask_var="highly_variable", random_state=42)
sc.pp.neighbors(adata, n_neighbors=15, n_pcs=30, metric="euclidean", random_state=42)
sc.tl.leiden(adata, resolution=0.5, random_state=42, flavor="igraph", n_iterations=2)
sc.tl.umap(adata, random_state=42)
```

4. **Separate exploratory clustering from differential testing and annotation:** Keep count-model inputs (`layers["counts"]`) separate from scaled/PCA/UMAP visualization spaces. Use dedicated reference-annotation and donor-aware pseudobulk/integration skills before claiming cell types or cross-condition differential expression.

## Sanity Ranges & Worked Checks

| Step / Setting | Typical Defaults / Checks | Common Pitfall |
| --- | --- | --- |
| Raw count conservation | `adata.layers["counts"]` non-negative integers, sparse | Calling `normalize_total` twice or losing raw counts breaks pseudobulk/scVI |
| `highly_variable_genes` | `n_top_genes = 2000–3000`; `seurat_v3` -> raw counts; `seurat` -> `log1p` | Passing `log1p` data to `seurat_v3` silently corrupts variance ranking |
| `n_pcs` / `n_neighbors` | `n_pcs = 20–50` (inspect elbow/variance ratio); `n_neighbors = 10–30` | Unpinned `random_state` changes UMAP/Leiden across runs |
| Leiden `resolution` | Typically `0.2–1.2`; check stability across resolutions | More Leiden clusters != more biological cell types |
| UMAP geometry | Local neighborhood visualization only | UMAP inter-cluster distances and cluster sizes are NOT quantitative |

## Stop / Reject Conditions

- **Reject** running count-based downstream tools (pseudobulk `DESeq2`/`edgeR`, `seurat_v3` HVG, `scVI`) on `log1p`-normalized or z-scored (`sc.pp.scale`) matrices.
- **Reject** presenting unsupervised Leiden clusters as confirmed biological cell types without canonical marker/reference evidence and donor/batch inspection.
- **Stop** before using `target_sum=None` across mixed sparse/dense backends or before claiming batch removal without running an explicit batch-integration audit.

## Acceptance Output

Return Scanpy/AnnData versions, cell/gene universe counts before and after filtering, layer provenance map (`X`, `layers["counts"]`, full-feature archive path), exact `target_sum`/HVG/PCA/neighbors/Leiden/UMAP parameters and seeds, and explicit marker/annotation status.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-normalization-clustering.md)
