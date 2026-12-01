---
name: scaffold-split-qsar-validation
description: "Audit molecular-property regression with chemical/group controls and choose scaffold or temporal holdouts for the intended prediction task."
---

# Validate scaffold-separated QSAR

Inherited procedure retained below. Historical runtime/evidence links describe their illustrative case scope; the paper-derived extension does not claim new engine qualification.

1. Define the property, label units and independent example grain. Preserve experimental versus predicted labels and source records. Choose an explicit repeated-measurement policy; keep aggregation, condition differences and label spread visible.
2. Freeze chemical-state identifiers, graph-derived features, grouping rule, split seed and held-out membership. A Bemis–Murcko scaffold split blocks shared declared scaffolds, not every form of chemical similarity or external-data leakage.
3. Audit exact chemical identities and scaffold groups across folds. State how acyclic molecules and stereoisomers are grouped. Report both group counts and sample counts; a fraction of groups is not necessarily the same fraction of molecules.
4. Build preprocessing and estimation as a training-only pipeline. Do not use measured labels, label-derived fields or source-fitted predictions as molecular features. Fit scalers, imputers and feature selection only on training data.
5. Evaluate an untuned simple model alongside a training-only baseline on identical held-out rows. Preserve predictions, MAE/RMSE units, R2 and failure accounting. Use separate development data for tuning and keep the held-out role intact.
6. Scope conclusions to the tested property and split. Prospective validation, uncertainty calibration and applicability-domain analysis need their own evidence.

Validate descriptor provenance and fit preprocessing only on training records. Inspect exact-state/scaffold overlap and declared independent groups before evaluating a predictor. Graph-feature or split consistency does not tune a model or establish external validation.

## Additional decision checks

- For qsar calibration and generalization across endpoints, read [public source metadata](../../../../citations/by-skill/scaffold-split-qsar-validation.md). Freeze chemical-state/group splits, preprocessing and fit/calibration/evaluation roles.

These checks preserve the original native/evidence scope.

## Paper-grounded decision extension

- **SC-Q1**: When trustworthy measurement/label-availability dates exist, compare a temporal holdout with the declared random/group split, using training-only preprocessing and a later untouched evaluation role. Make missing dates an explicit limit. Every component measurement in an aggregated training label must have been available before the cutoff; recompute aggregates without future measurements and leave missing availability dates unresolved. Temporal validation is an estimate of a chosen future task, not guaranteed external calibration or a mandate for one fraction/algorithm. The inspected SIMPD2023 primary methods support this project- and information-order-specific scope.

Read [source-located decisions](../../../../references/guide-10445a09c5c6e77d.md) when applying these branches. [public source metadata](../../../../citations/by-skill/scaffold-split-qsar-validation.md) preserves original a separately chosen implementation and negative scope. No scientific engine/model performance benchmark was run.

## Retained interpretation checks

Freeze chemical-state/group splits, preprocessing and fit/calibration/evaluation roles. Report endpoint-specific baselines, applicable-domain proxies and empirical interval coverage without universal guarantees. A single retrospective solubility split does not transfer a calibrated ADMET claim to different chemistry or endpoints.

## Historical qualification

A retrospective scaffold split, fixed feature policy and matched baseline do not establish prospective independence, external calibration or transfer to another endpoint. Report metric units, eligible groups and the actual protected evaluation scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/scaffold-split-qsar-validation.md)
