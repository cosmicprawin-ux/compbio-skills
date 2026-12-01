---
name: plm-feature-fusion
description: "Join sequence and structure features for a protein model using stable identities, matched residue axes and train-only preprocessing."
---

# Feature fusion

1. Inventory each input representation, model, residue map and any missing modality.
2. Join by stable protein/residue keys, reject missing or conflicting keys and keep feature dimensions and numerical scales explicit.
3. Compare fusion with each constituent representation under the same held-out split. Record calibration, missing-modality behavior and any trainable fusion layers.

## Practical reference

Read [public source metadata](../../../../citations/by-skill/plm-feature-fusion.md) for concrete definitions, checks and examples.

Nonlinear fusion training was outside this check.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

## Additional decision checks

- For downstream task training and real label contracts, read [public source metadata](../../../../citations/by-skill/plm-feature-fusion.md).

A shared row count is insufficient: audit duplicate keys, row permutations, deliberate shuffled-modality controls and missing-modality policy. Distinguish missing indicators from real zero-valued features; fit each scaling transform on training records only. Compare concatenation, score blending, gates or attention under the same endpoint/split; return the join audit, fitted transforms/model and constituent-versus-fusion evaluation when requested. A supplied matrix can still be joined/exported before a biological study is available.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-feature-fusion.md)
