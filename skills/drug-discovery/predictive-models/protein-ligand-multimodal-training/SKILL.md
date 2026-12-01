---
name: protein-ligand-multimodal-training
description: "Use when building downstream protein-ligand predictors from embeddings, molecular representations, assay features or adapter fine-tuning."
---

# Protein-ligand feature fusion and adaptation

Start with the biological endpoint, deployment domain and protected split. Record protein and ligand identity mappings before embedding. Keep kcat, Km, Ki, binding affinity and cellular response as separate targets with their own units, censoring, assay conditions and aggregation policies. A shared enzyme–chemical pair does not make those observations interchangeable. Join modalities by unique keys rather than row order; reject duplicates, missing keys, bool/nonfinite features and mismatched sample counts. Declare sequence truncation, residue masking, pooling, chemical sanitization and stereochemistry policy.

Cache frozen features with hashes for input, checkpoint/revision, tokenizer, layer/pooling, precision and software. A change to backbone/adapters, tokenization or preprocessing invalidates the affected cache. Never train an adapter while reusing embeddings from an earlier backbone as though they were updated. Fit scaling and feature selection on train only.

First fit a regularized frozen-feature head with identical splits and label transforms. Compare protein-only, ligand-only, assay-only and fused features; add shuffled-modality and missing-modality controls. Then consider concatenation/gated/cross-attention fusion only when sample support and measured gains justify complexity. Do not assume architecture superiority from another endpoint.

Compare frozen-head, adapter and full tuning under matched data, seeds, validation stopping and compute accounting. Keep the final test untouched. This lane has not run a new PLM or adapter.

Report test error and uncertainty by domain, with actual independent sample counts and feature missingness. The available native Ridge/join controls establish numerical mechanics on synthetic features, not representation quality or a protein-ligand benchmark.

## Evidence and qualification

Read [public source metadata](../../../../citations/by-skill/protein-ligand-multimodal-training.md) for captured references and tool-specific limits. Local checks are recorded in the separate execution profile; native numerical controls do not establish model accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-ligand-multimodal-training.md)
