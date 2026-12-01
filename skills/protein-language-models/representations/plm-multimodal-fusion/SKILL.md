---
name: plm-multimodal-fusion
description: "Design and validate protein feature fusion across language embeddings, aligned structural features or physicochemical descriptors using keyed identities, controlled ablations and explicit modality masks."
---

Read [public source metadata](../../../../citations/by-skill/plm-multimodal-fusion.md) before choosing concatenation, late fusion, gating or cross-attention. Prefer the least complex method that answers the task under matched data/splits; this skill makes no architecture recommendation without independent validation.

Bind every modality to protein/sequence identity, residue map where applicable, source version, units, confidence and missingness. Reject duplicate keys and missing keys unless a declared missing-modality model/mask handles them. A successful array concatenation does not establish that rows describe the same residue or that structure was available at the prediction date.

Compare each modality alone, parameter/data-matched fusion, shuffled-modality and missing-modality controls under the same frozen family/scaffold splits. Train scalers, modality selection, gates and projections on eligible training data; choose architectures on validation, calibrate separately and evaluate the test once.

These are two sequence representations and an input-derived target. No structural/physicochemical biological endpoint was evaluated; generic cross-attention is not a ProSST reproduction. [public source metadata](../../../../citations/by-skill/plm-multimodal-fusion.md) and [public source metadata](../../../../citations/by-skill/plm-multimodal-fusion.md).

## Practical contract and result

Choose concatenation, late fusion, bounded gating or cross-attention under matched data and capacity. Specify whether late fusion averages probabilities, logits or same-unit regression predictions; align target/class order and validate the frozen fusion rule. Logit averaging differs from probability averaging and does not by itself establish calibrated probabilities. Fit calibration separately when calibrated-probability interpretation is requested or claimed. Cross-attention needs residue/context axes, per-protein boundaries, masks and an explicit fallback for all-masked keys. Sequence-derived descriptors are not independent evidence for a sequence-derived target. Return modality identity/map/missingness, the selected fusion rule, train-fitted transforms and matched ablation results when available.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/plm-multimodal-fusion.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-multimodal-fusion.md)
