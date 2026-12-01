---
name: plm-training-data-and-checkpoint-audit
description: "Audit protein model training-corpus claims, checkpoint identity, dimensions, tokenizer compatibility and reproducible provenance."
---

1. Record the repository revision, checkpoint identifier, configuration, tokenizer and weight provenance. Attribute training-corpus claims to the exact release.
2. Distinguish pretraining sequences, continued-pretraining corpora, labeled supervision, retrieved family context and predicted structures supplied at inference.
3. Check model width, representation layer and vocabulary against actual tensors or a native configuration. Record missing or contradictory fields with their source.
4. Bind cache reuse to sequence identity, input tracks, residue mapping and output shape. Preserve unresolved metadata without silently normalizing it.

A direct ESM-2 3B cache readback found width 2560 while one source summary block reported width 1280 and 33 layers. That conflict is recorded for the original artifact.

In the audit receipt, distinguish raw sequence totals, clustered representatives, sampled tokens and repeated epochs. Record release dates, experimental versus predicted structures and inference-supplied annotations separately. A cache identity includes sequence and track hashes, tokenizer/configuration, layer, residue map, crop/window policy, dtype and pooling; preserve both sides of any contradiction.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-training-data-and-checkpoint-audit.md)
