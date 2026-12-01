---
name: plm-adaptation-design
description: "Design and audit supervised protein language model adaptation, choosing frozen heads, LoRA, bottleneck adapters, quantized adaptation or full tuning with leakage-aware losses and evaluation."
---

Use for an already specified PLM adaptation task. Source traceability: [public source metadata](../../../../citations/by-skill/plm-adaptation-design.md); source decisions and their limits are in [paper decisions](../../../../references/guide-f0e69f57011835ab.md).

Declare protein/residue/pair/variant/assay observation unit, labels/units/missingness and intended generalization. Keep CE on raw logits versus multilabel BCEWithLogits versus scaled regression distinct; mask padding/special/unlabeled residues in losses and denominators. Freeze family/scaffold/endpoint roles and train-only preprocessing; holdout labels cannot select heads, calibration or checkpoints.

Choose a frozen-backbone baseline and an adaptation candidate on the same eligible independent examples. Record per-arm pooling, head, context/window and task level. Schmirler's frozen mean pooling and ESM2 fine-tuned CLS pooling were different; such a comparison is not a pure estimate of adapter effect (ML-FT-01).

LoRA, nonlinear bottleneck adapters, DoRA, QLoRA and full tuning have different parameter/arithmetic contracts. Frozen embeddings cannot train changing representations.

Declare validation checkpoint selection and seed/selection budget in advance. Retain seed-level outcomes and exclusions; neither seed variation nor many residue rows supplies independent biological replication (ML-FT-02). The paper's alternate-PEFT comparison covered one model/task; module/rank, precision and GPU-size examples are not universal recommendations (ML-FT-03). Resource efficiency must be measured on the intended backend/length/batch.

Return a conditional method choice, exact comparison/configuration, unchanged evaluation roles and unresolved capabilities. Historical native LoRA round trips remain software evidence only; this batch performs no forward pass or training. See [public source metadata](../../../../citations/by-skill/plm-adaptation-design.md).

Protect both protein endpoints for pair tasks when the desired generalization requires it; a random edge split can leak proteins. Variant splits must distinguish within-protein landscapes from unseen-protein prediction. Include trained biases, norms and the head in trainable counts. Report metrics and uncertainty at the independent protein/assay/group level, with task-appropriate imbalance, regression/ranking or probability measures. Optimizer-state restoration alone does not establish a matched resumed next-step trajectory.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-adaptation-design.md)
