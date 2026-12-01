---
name: openfold3-prediction-workflow
description: "Prepare an OpenFold3 prediction using the correct query schema, parameter set and release-compatible environment."
---

# OpenFold3 release and parameter compatibility

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

OpenFold3 query JSON, specified model parameter release, component definitions, MSA/template settings and local database/cache paths.

1. Select the parameter set and supported OpenFold3 version together before setup; do not mix preview weights with an arbitrary newer package.
2. Prepare the versioned query JSON and verify chains, molecular composition, alignments and templates.
3. Use a local compatible runtime and separate preprocessing/inference phases. The upstream quick start uses a public MSA service; cached or local inputs need an explicit alternative.
4. Retain all sampled structures, confidence sidecars and exact checkpoint/configuration provenance.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/openfold3-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Documentation or a model card does not establish an installed runtime. No OpenFold3 inference was performed. Do not equate the OpenFold3 line with the original AF2 OpenFold.

## Additional decision checks

- For operational depth of documented predictors, read [public source metadata](../../../../citations/by-skill/openfold3-prediction-workflow.md). Distinguish installed/importable assets, successful model load, native forward, export/readback and default-quality inference.

These checks preserve the original native/evidence scope.

## Pinned release source

These release-specific decisions do not establish an installed or tested runtime.

## Practical contract and result

For pinned revision 5f594721a9bece07d50168b0280f8994185cb0de, input JSON contains queries with chains; use_msas/use_main_msas/use_paired_msas are query-level fields, not chain fields. Chain definitions preserve unique chain_ids and molecule_type. Ligand smiles and ccd_codes are mutually exclusive; supported value forms remain release-specific. ColabFold-server mode populates/overrides supplied MSA/template-alignment paths, so explicitly select precomputed/local mode when those files must be honored. The logged top-level seeds field is output reference metadata, not query input; configure seeds through the runner/CLI. Return query/config/parameter identities and mode-specific output/confidence pairings.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/openfold3-prediction-workflow.md) records changes and actual inspected sources; the public citation page supplies source context.

## Release-sensitive decision checks

Treat code, parameters and feature caches as one compatibility contract. Official v0.5.0 (2026-08-21) replaces preview 2 parameters and states those weights do not function correctly with openfold3>=0.5; retain a pinned older environment for reproducing preview 2, rather than mixing it with new code. Version 0.5.1 (2026-10-28) requires Python>=3.12 and changes seeding/feature behavior, including the MSA deletion-value scale. Regenerate or explicitly verify affected features and preserve old output identities when migrating. Record the actual parameter file/hash and training evidence; the release-note checkpoint label and filename differ, so neither name alone establishes a data cutoff. No OpenFold3 run is qualified by this documentary review.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/openfold3-prediction-workflow.md)
