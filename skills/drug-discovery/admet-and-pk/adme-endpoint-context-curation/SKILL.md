---
name: adme-endpoint-context-curation
description: "Curate assay-specific ADME and toxicity endpoints and audit ADMET tool comparisons, label context, coverage and validation independence."
---

# Curate ADME endpoints and assay context

## Decision procedure

Retain exact chemical state, parent/source identifiers, endpoint, units, assay context, pH, temperature when applicable, value and censoring relation. Distinguish logD at pH7.4, neutral logP and logS. A shared dimensionless numeric representation does not make these measurements interchangeable.

Use stable row identities and explicit parent/group policies before joins or split creation. Preserve invalid or ambiguous rows with reasons. Export curated data and reopen it, checking identity, values, row count and conditions. Deduplication does not create independent biological measurements.

Compute exact differences only for compatible endpoint, units and conditions with exact observations. Censored values require interval-aware treatment; missing conditions do not license a comparison. A separately chosen implementation checks already normalized records and cannot infer assay equivalence from a free-text description.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://doi.org/10.6019/chembl3301361](https://doi.org/10.6019/chembl3301361)
- [https://github.com/deepchem/deepchem/blob/master/deepchem/molnet/load_function/lipo_datasets.py](https://github.com/deepchem/deepchem/blob/master/deepchem/molnet/load_function/lipo_datasets.py)

Source instructions, data, model weights and scientific evidence retain their own rights and validation boundaries.

## Assay-specific evidence interpretation

Keep individual biochemical/transport/ion-channel or cellular readouts distinct from integrative stability and whole-organ toxicity outcomes. Record assay/chemical context and relevant counter-assay controls before pooling heterogeneous labels or interpreting a model as a global ADMET score. Partition evidence by endpoint, assay and source condition; distinguish measured experimental labels from a planned open-data effort or computational proxy. [DA-A01](../../../../references/guide-3b5cd005b4b82dc0.md)

Compare tools endpoint by endpoint with exact label definitions, threshold, version/date, applicability coverage and missing/abstaining predictions. Retain training-overlap uncertainty and the balanced subset sampling scheme; do not derive population predictive values from balanced benchmark prevalence. Report sensitivity/specificity separately, confusion counts and coverage on the declared eligible denominator. Mark unseen-chemical-space independence unverified when training data or update history are opaque. [DA-A02](../../../../references/guide-3b5cd005b4b82dc0.md)

The source-derived additions retain their original limits in [paper decisions](../../../../references/guide-3b5cd005b4b82dc0.md). Existing controls do not reproduce paper experiments or establish biological accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/adme-endpoint-context-curation.md)
