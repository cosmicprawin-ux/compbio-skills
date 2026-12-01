---
name: single-cell-integration-validation
description: "Decide whether integration is justified and check batch correction for confounding and preservation of biological signals."
---

# Single cell integration validation

Define the biological comparison and batch/assay structure before selecting integration. Explore uncorrected representations and distinguish a display-oriented embedding from a model used for inference. An apparent batch pattern may also carry tissue, donor, treatment or developmental biology.

Check overlap and design estimability. Perfect batch-condition aliasing cannot be repaired into a separately identifiable condition effect by ComBat, Harmony, scVI or attractive mixing. If needed, compare a simple uncorrected baseline with suitable corrections using both batch-removal and biological-preservation evidence. Do not use label mixing alone, or treat supplied/derived labels as independent ground truth.

Use method-specific inputs and include declared biological covariates where appropriate. The native ComBat example uses explicitly modeled balanced log-expression with a known cell-state signal. It checks implementation behavior, not real-cohort integration quality. Keep normalized/corrected values separate from raw count layers and donor-aware inference.

Record which variables are protected, reference/query roles, feature overlap, model training/tuning scope and sensitivity to method/settings. Reject unidentifiable designs, report unsupported correction claims and retain the uncorrected reference. Runtime and resource readiness belong to the separate execution context.

Read [public source metadata](../../../../citations/by-skill/single-cell-integration-validation.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

Return the integration rationale, uncorrected reference, protected covariates and both batch-removal/biological-preservation checks. A balanced modeled ComBat example qualifies a known constructed signal, not all real-cohort integration. Batch-condition aliasing remains an identifiability limit regardless of visual mixing.

## ComBat and optional scvi version boundary

For Scanpy ComBat with categorical covariates, check the1.12.6 (2026-11-05) singular-design/wrong-values fix before adopting a new stack. It does not repair biological confounding. If selecting scvi-tools, bind model class, registry and save format;1.5.2 changes the default MULTIVI protein-decoder parameter count, making affected older checkpoints incompatible. These are conditional implementation boundaries, not evidence that a new integration method preserves biology better. [Scanpy notes](https://scanpy.scverse.org/en/1.12.x/release-notes/), [scvi notes](https://docs.scvi-tools.org/en/stable/changelog.html).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-integration-validation.md)
