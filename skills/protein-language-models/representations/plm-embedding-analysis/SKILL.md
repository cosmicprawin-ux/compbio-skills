---
name: plm-embedding-analysis
description: "Review residue and pooled protein embeddings for cache identity, pooling semantics and justified similarity analysis."
---

# Review protein embedding artifacts

Bind every residue/pooled feature artifact to exact sequence and ordered residue keys, model/checkpoint, layer, dtype, track inputs and implementation revision. A cache is reusable only when all required identities and transformations match; equal shape alone is insufficient. Preserve chain maps, truncation, masks and window-overlap weights.

For each protein, select H[attention_mask AND NOT special_tokens_mask] under the actual tokenizer's conventions; verify that row count matches represented residues before pooling. Reject zero eligible rows and nonfinite retained values. Exclude special/padding rows before reduction so excluded NaNs do not propagate. Use the same declared pooling and normalization when comparing artifacts.

Cosine similarity is mathematically defined for nonzero finite vectors in the same numeric coordinate space. A scientifically interpretable comparison additionally requires compatible model/layer/pooling spaces or a justified alignment between them; equal width alone does not establish this. Report zero-vector or nonfinite cases as undefined. Euclidean distance and dot product have different magnitude dependence.

Chunked or multichain features need explicit key/overlap maps before aggregation; never infer correspondence from dimensions.

State the requested downstream analysis and distinguish representation geometry from biological similarity. Compare methods on matched independent proteins and labels with leakage controls before biological claims. Return bound residue/pooled artifacts, cache eligibility/reasons, metric definition, rejected/undefined cases and the source/validation evidence supporting any interpretation.

No model, cached feature artifact or scientific performance result is bundled.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-embedding-analysis.md)
