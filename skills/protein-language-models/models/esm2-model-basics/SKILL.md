---
name: esm2-model-basics
description: "Use ESM-2 with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ESM-2 with Its Checkpoint Contract

Run ESM-2 (bidirectional masked-language transformer with RoPE, pretrained on UniRef50/D ~65M sequences) with pinned legacy/HF loaders, exact layer indices, and verified BOS/EOS/padding token offsets.

## Decision Procedure & Commands

1. **Pin the backend loader explicitly:** The original `fair-esm` repository (`github.com/facebookresearch/esm`, archived to Biohub `esm-archive`) shares the Python `esm` import name with the newer Biohub ESM3/ESMC SDK, which is **not** a drop-in loader for legacy ESM-2 checkpoints. Pin either legacy `fair-esm` or Hugging Face `transformers` (`facebook/esm2_*`) and verify exact checkpoint dimensions.
2. **Extract per-residue and mean-pooled embeddings excluding BOS/EOS/PAD tokens:**

```python
import torch, esm  # legacy fair-esm (pin package version; do not confuse with Biohub esm3 SDK)

model, alphabet = esm.pretrained.esm2_t33_650M_UR50D()
model.eval()
batch_converter = alphabet.get_batch_converter()
_, _, tokens = batch_converter([("p1", "MKTAYIAK")])  # shape: [1, L + 2] = [BOS, res_1..L, EOS]
with torch.no_grad():
    out = model(tokens, repr_layers=[33], return_contacts=False)
reps = out["representations"][33]            # [1, L + 2, 1280]
residue_emb = reps[0, 1 : 1 + len("MKTAYIAK")]  # slice out BOS (idx 0) and EOS/PAD!
mean_emb = residue_emb.mean(dim=0)           # [1280]
```

3. **Keep residue indexing exact:** For 1-based sequence position `p` (`1..L`), verify `seq[p - 1] == WT`; with 1 leading BOS token, its token index is `p`. Retain checkpoint name, layer index, pooling rule, and sequence map with exported arrays.

## Sanity Ranges & Worked Checks

| ESM-2 Checkpoint | Layers (`repr_layers` final) | Embedding Width | Notes |
| --- | ---: | ---: | --- |
| `esm2_t6_8M_UR50D` | `6` | `320` | Fast smoke/baseline |
| `esm2_t12_35M_UR50D` | `12` | `480` | Lightweight representation |
| `esm2_t30_150M_UR50D` | `30` | `640` | Compact standard |
| `esm2_t33_650M_UR50D` | `33` | `1280` | Widely used default |
| `esm2_t36_3B_UR50D` | `36` | `2560` | High-capacity encoder |
| `esm2_t48_15B_UR50D` | `48` | `5120` | Very high VRAM |

- **Sanity check:** `residue_emb.shape == (L, width)`, all values finite, and mean-pooling over unpadded slice `reps[b, 1:1+L_b]` gives identical vectors regardless of batch padding length.

## Stop / Reject Conditions

- **Reject** pooling over raw `reps.mean(dim=1)` without masking out BOS (`0`), EOS (`L+1`), and `<pad>` tokens (causes batch-size-dependent embedding drift).
- **Reject** mixing `fair-esm` and Biohub `esm` SDK imports in the same environment without verifying the loaded module and checkpoint digest.
- **Stop** before treating dimensionless ESM-2 likelihood ratios as calibrated `ΔΔG` or experimental fitness without task-specific validation (ESMFold adds a separate structure module).

## Acceptance Output

Return pinned package/backend version, exact checkpoint ID, `repr_layers`, `(L, width)` shape verification, BOS/EOS/PAD exclusion confirmation, and array digests. See [checkpoint reference](../../../../references/guide-e552667dd15177e7.md), [general PLM guide](../../../../references/guide-57e12f75ff7309b6.md), and [primary legacy repository](https://github.com/facebookresearch/esm).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esm2-model-basics.md)
