---
name: single-cell-spatial-communication
description: "Assess LIANA+ cell-cell communication hypotheses using measured ligand/receptor subunits, independent samples, spatial context and confounding controls."
---

# Single-cell and spatial communication inference

Use to analyze putative intercellular signaling from dissociated single-cell, spatial or multi-omic measurements with LIANA+. Keep the inference level explicit: expression-based ligand-receptor eligibility, spatial association, differential communication and a sign-coherent network hypothesis are different claims.

## Required inputs

Require species and gene IDs, expression layer/normalization, cell/spot and sample IDs, donors/replicates, cell-type/state assignments and QC; condition/time and relevant covariates. For spatial claims require observed coordinate units, registration, segmentation/spot resolution, tissue boundaries and neighborhood construction. Pin ligand/receptor resources, complexes/subunits, mediator types, resource lineage/license, scoring method and thresholds. Do not infer a spatial measurement from dissociated cells.

## Workflow

1. State the biological question and measurement level. LIANA+ integrates existing methods and prior knowledge across single-cell and spatial data; its output remains an inference under assumptions. A rank aggregation or consensus score is not calibrated probability or direct ligand binding.
2. Audit sample replication, normalization, cell assignment, detection and contamination. Use donors or biological samples for condition comparisons, keeping cell abundance and within-type expression effects separate. Assess doublets, ambient RNA, segmentation leakage and tissue composition before interpreting rare interactions.
3. Harmonize resource and expression identifiers. Preserve mediator and relation type, source lineage, signaling direction and complexes. For a heteromeric ligand or receptor, require the relevant measured subunits according to the method's documented aggregation; do not promote one expressed subunit into a complete receptor. Missing/unmeasured subunits mean eligibility is unsupported, not that the entire tissue lacks signaling.
4. Record minimum expression/detection fractions, cell counts and sample coverage. Check score/rank direction, filtering and consensus configuration in the pinned API. Keep rejected interactions and reasons. Reject boolean/nonfinite measurements, impossible detection fractions and whitespace identities/context.
5. Use observed spatial neighborhoods only for a spatial analysis and test sensitivity to distance scale, spot mixing and sample boundaries. Never connect positions from different tissue sections as neighboring cells. Where supported use structured nulls that preserve sample/cell-type/spatial design; simple global shuffling can destroy the confounding structure.
6. Separate dissociated expression eligibility from spatial co-localization and from function. Receptor expression does not establish protein abundance, ligand secretion, binding, pathway activation or causality. A causal-network optimization is a model-constrained hypothesis and requires orthogonal perturbation/biochemical validation.
7. Report sample-level consistency and effect size, multiple-testing policy, resource overlap, cell-composition sensitivity, spatial assumptions and failed coverage. Prioritize hypotheses with supporting independent measurements without claiming that expression alone validates them.

## Outputs and checks

Return sample-resolved interaction scores and eligibility/coverage tables; complex subunit ledger; spatial neighborhood/null specification when applicable; uncertainty/confounding report; and validation hypotheses. Synthetic checks cover complete/missing subunits, detection fraction, invalid numbers and strict boolean assertions of spatial context availability. These flags do not inspect actual coordinates, registration or neighborhoods; a true flag is an assertion only. String/dict/numeric/NumPy-boolean flags are rejected, and a false availability assertion blocks a spatial request. LIANA+ is documented but not executed here; these checks do not infer observed biology.

## Boundaries

Dissociation removes spatial arrangement; spatial co-localization does not identify secretion or receptor binding. Shared priors across tools are not independent confirmations. Missing tissue, expression, coordinates or replicated context prevents the corresponding claim. No patient or clinical decision is supported.

## Saved references

- [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md).
- [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md).
- [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md).
- [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md).

Source-derived claims and exact passage locators are in [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md). Implementation interpretation is separated in [public source metadata](../../../../citations/by-skill/single-cell-spatial-communication.md). The [execution profile](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/cellular-system-controls/SKILL.md) documents the limited checks.

## Practical result and retained limits

A dissociated-data request can return expression eligibility and a complex-subunit/coverage ledger while explicitly leaving spatial co-localization unsupported. A true spatial-availability flag is an assertion, not inspected coordinates/registration/neighborhoods; the corresponding spatial claim still needs those artifacts. Return sample-resolved eligibility/scores, measured required subunits, resource/relation/normalization provenance, failed coverage and design-matched spatial/null specifications when present. LIANA+ prior-guided sign-coherent optimization remains a hypothesis and shared resource priors are not independent confirmations.

## Method-specific LIANA version boundary

When migrating the CellPhoneDB scoring path, record LIANA version, resource and expr_prop. LIANA2.1.1 (2026-11-08) applies the zero-mean rule to permuted data too; some sparse-interaction P values at expr_prop=0 change while observed means do not.2.1.2 updates Scanpy API compatibility. Compare the same eligible cells, observed scores and permutation P values before attributing changed calls to biology; these fixes do not turn inferred communication into measured binding. [Official releases](https://github.com/saezlab/liana-py/releases).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-spatial-communication.md)
