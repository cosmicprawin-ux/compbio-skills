---
name: plm-adapter-identity-cache
description: "Audit protein model adapter targets, trainable parameters, frozen-weight invariance, checkpoint identity and embedding-cache invalidation before reusing adapted models."
---

Read [adapter evidence](../../../../references/guide-d8475309e9e4fcbd.md) and the model's actual module tree. Treat fair-esm ESM2, Hugging Face ESM2, ESMC and T5-family implementations as different backends. Suffixes such as q_proj/v_proj, query/value and q/v are examples, not interchangeable target lists.

Resolve every configured target to a supported layer and record full module names, dimensions, rank, alpha/scaling, dropout, biases, any modules_to_save and trainable head. Fail when a requested module is absent, duplicated unexpectedly or has an incompatible shape. Compute expected factor counts as r*(in+out) per adapted linear layer, then compare actual trainable names/counts. Extra trainable parameters require explanation. A count alone does not prove optimizer updates: verify nonzero finite gradients and observed parameter changes over sufficient steps; B initialized to zero can give A zero gradient on the first step.

Snapshot original weights or digests before disposable training and verify frozen weights afterward. Full source checkpoints are read-only. Merge only a disposable copy and separately check merged outputs with dtype-appropriate tolerance.

Save supervised heads plus optimizer/scheduler/scaler/RNG and progress for training resume; adapter inference reload alone does not prove resumability. Native custom LoRA format is not a PEFT checkpoint without an explicit tested conversion.

Backbone/adaptation changes invalidate embeddings even when sequence IDs stay identical. Head-only updates do not invalidate unchanged backbone embeddings, but head predictions require the new head identity. Reject cache hits with changed identity before consuming arrays.

Use [public source metadata](../../../../citations/by-skill/plm-adapter-identity-cache.md) only within its tested scope.

## Practical contract and result

Retain the distinction between inference reload, restored optimizer state and a matched resumed update. Its restored step/state does not establish next-update trajectory equivalence.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/plm-adapter-identity-cache.md) records changes and actual inspected sources; the public citation page supplies source context.

## Adapter format and version migration

For a PEFT-package export, keep adapter_config.json and adapter_model weights with the exact base revision; a custom LoRA state dictionary is not automatically that format. Resolve loaded module names/shapes after any Transformers weight conversion. If adapting a full encoder-decoder model with Transformers>=5.18.0, account for the compatibility fix introduced in PEFT0.21.2 (2026-10-01); this does not diagnose every encoder-only path. Preserve the custom fair-esm documented context. [PEFT releases](https://github.com/huggingface/peft/releases), [checkpoint format](https://huggingface.co/docs/peft/en/developer_guides/checkpoint).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-adapter-identity-cache.md)
