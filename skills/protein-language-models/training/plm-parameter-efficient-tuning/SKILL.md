---
name: plm-parameter-efficient-tuning
description: "Plan protein model full fine-tuning or adapters with checkpoint-compatible modules, reproducible training and protected evaluation."
---

# Parameter efficient tuning

1. Start with the label and split protocol, then choose frozen features, full tuning or a parameter-efficient adapter based on the intended adaptation.
2. Resolve exact target modules, trainable parameter count, precision and optimizer state from the checkpoint. Validate held-out behavior and loading of the exported artifact. Keep supervised heads and adapters separate from pretraining likelihood claims.

## Practical reference

Read [public source metadata](../../../../citations/by-skill/plm-parameter-efficient-tuning.md) for concrete definitions, checks and examples.

Read [public source metadata](../../../../citations/by-skill/plm-parameter-efficient-tuning.md) for the artifact and tested boundaries. This is a native fair-esm wrapper; PEFT-package integration and biological model improvement are not established.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

## Additional decision checks

- For adapter training beyond engineering round trip, read [public source metadata](../../../../citations/by-skill/plm-parameter-efficient-tuning.md).

For an out×in standard linear target and rank r, count r(in+out) LoRA parameters, plus trained biases/head separately; resolve actual matched modules and reject empty/unintended matches. Confirm the real forward calls wrapped modules: fused raw-weight projection can bypass wrappers. For exact continuation, save the needed optimizer/scheduler/RNG/data state and validate resumed updates; plain weight reload or disposable merge parity is a different claim.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-parameter-efficient-tuning.md)
