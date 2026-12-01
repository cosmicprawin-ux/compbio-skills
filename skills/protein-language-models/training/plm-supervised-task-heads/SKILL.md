---
name: plm-supervised-task-heads
description: "Prepare frozen protein features and supervised task heads with explicit labels, masking, group splits and evaluation."
---

# Supervised task heads

1. Define the deployment label, unit and observation level. Freeze task-appropriate training, validation and final-assessment roles and independent observation groups before selecting model settings. Require parent/family disjointness when it defines the claimed generalization or independence; a within-parent variant task may deliberately share its parent while separating variant/assay observations and replicate lineages.
2. Fit any scaler or feature transformation on training data. Record whether the backbone is frozen and how residue or pooled features feed the head.
3. Match prediction rows to labels by stable keys, verify missing-label masks and report both sample-level and protein-level aggregation where appropriate.

## Practical reference

Read [public source metadata](../../../../citations/by-skill/plm-supervised-task-heads.md) for concrete definitions, checks and examples.

The archive replay verified a three-member task-head ensemble on 2489 existing rows. It exercises aggregation; no new head was trained here.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

## Additional decision checks

- For downstream task training and real label contracts, read [public source metadata](../../../../citations/by-skill/plm-supervised-task-heads.md).

A prediction row may be a protein, residue, variant, assay observation or pair; retain that unit, missing-label mask and target transformation in the exported head. Ignore padded labels in residue losses and metrics. Save preprocessing, feature recipe and class/regression definitions with weights, and evaluate the actual reloaded inference artifact. Count effective independent labeled groups after filtering; archived prediction replay does not qualify a newly trained head.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-supervised-task-heads.md)
