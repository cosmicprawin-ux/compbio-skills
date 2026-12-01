---
name: protein-benchmark-split-audit
description: "Check exact sequence overlap, related-group leakage, and test-label availability before interpreting protein model evaluation."
---

# Audit protein benchmark splits

1. Pin normalization, record IDs and sequences before counting cross-split duplicates. Check exact sequence hashes across splits independently of accession strings.
2. Choose a relatedness definition suited to the endpoint and record the clustering method, version, threshold and alignment coverage. Audit preassigned relatedness groups against split membership and count remaining independent groups with usable labels.
3. Record the model checkpoint and pretraining corpus evidence separately. Report pretraining overlap as unknown when the membership evidence is unavailable.

## Additional decision checks

- For evaluation leakage and score calibration, read [public source metadata](../../../../citations/by-skill/protein-benchmark-split-audit.md). Separate exact duplicates, homology/family groups, assay dependencies, retrieval prompts and possible pretraining exposure.

Trace learned imputation, scaling, resampling, feature selection and model choice to allowed fit records. Justify feature availability at prediction time and the test population for the scientific claim. Retain fit/calibration/test ledgers, preprocessing lineage, feature timestamps, duplicate/dependence audits and unknown pretraining exposure. Explicit transductive feature use is a separate declared contract. Return the audit and remaining independent usable-label groups; missing pretraining membership does not erase the useful overlap checks that can be completed.

## Clustering version changes the split input

Freeze clustering algorithm/version/options and the resulting membership with every protected split. MMseqs2 release19 (2026-11-19) changes the protein Linclust stage, including its use in cluster, to Linclust2; --linclust-version1 selects the prior stage. Record --cluster-version separately: Cluster1 remains the default. Regenerating clusters under new defaults changes the independence groups and does not preserve an old split merely because the identity threshold is unchanged. Audit pairwise cross-split relatedness and retained independent labels separately. [Official release notes](https://github.com/soedinglab/MMseqs2/releases/tag/19-ab57c).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-benchmark-split-audit.md)
