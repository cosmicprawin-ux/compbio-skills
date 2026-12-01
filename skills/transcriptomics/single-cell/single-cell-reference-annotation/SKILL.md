---
name: single-cell-reference-annotation
description: "Map single-cell labels using compatible references, explicit feature contracts, uncertainty and protected donor/query roles."
---

# Single cell reference annotation

Record reference and query species, tissue, assay, feature namespace/version, source-study/donor identities, preprocessing and label provenance. Prefer biologically compatible references and record any deliberate cross-tissue/species extrapolation. Harmonize compatible feature IDs with an explicit mapping; duplicated symbols or mismatched order must not silently change the model's input.

Separate manual marker hypotheses, supervised labels and reference transfer. With Scanpy ingest, fit the reference representation first and use the required matching feature order and neighbor graph. Version-specific runtime requirements can exceed a short API example: the tested 1.10.4 interface also needed reference UMAP initialization even for a PCA-only query mapping.

Preserve closed-set predictions, supporting scores and an unknown/ambiguous option. A neighborhood-support cutoff is an uncalibrated abstention rule, not a probability of cell identity. Unknown populations can be confidently mislabeled; inspect markers and reference coverage and avoid unsupported fine subtypes. Reference quality and biological similarity constrain label credibility.

Inspect every retained embedding field. A transfer can leave inherited source coordinates under a default plotting key even when only PCA was newly mapped. Explicitly label source-provided coordinates or remove the stale default, and retain the new mapping separately with per-field provenance.

For an evaluation, keep donors/studies disjoint as required by the claim and account for reference/pretraining overlap and source-wide curation. The native holdout demonstration compares transferred labels with supplied labels from the same processed study. Its concordance is operational agreement, not external annotation accuracy. Record reference/query IDs, features, seeds, confusion/support summaries and unresolved labels. Preserve original query counts and labels as separate fields.

Keep CELLxGENE release/dataset citations, primary-data flags and source-study lineage with atlas-derived references. Duplicate-cell filtering does not prove independent donors or an uncontaminated test set.

Read [public source metadata](../../../../citations/by-skill/single-cell-reference-annotation.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

Return reference/query feature and donor/study roles, original versus newly mapped embeddings, supplied labels, support and unknowns separately. The retained 0.924 closed-set agreement and 0.6 support abstention threshold are within-study operational facts; they are not external accuracy or calibrated identity probabilities.

## Version-specific reference projection

Preserve the historical Scanpy1.10.4 example. For newly selected ingest backends, account for the1.12.3 (2026-07-24) reference-mean centering fix and1.12.6 (2026-11-05) fix to hardcoded PC truncation when reference neighbor parameters omit use_rep/n_pcs. Record the actual reference mean, feature order and PC count used, and compare projected coordinates and keyed labels before interpreting a version change biologically. [Official release notes](https://scanpy.scverse.org/en/1.12.x/release-notes/).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-reference-annotation.md)
