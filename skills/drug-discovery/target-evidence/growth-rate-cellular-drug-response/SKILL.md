---
name: growth-rate-cellular-drug-response
description: "Interpret cell-count drug-response experiments with growth-rate normalization, assay provenance, dose-response censoring and independent replicate controls."
---

# Growth-rate-aware cellular drug response

Use for an endpoint or time-course proliferation experiment when initial and matched untreated counts are available. Use GRmetrics for GR-specific calculations when its runtime is verified, and pertpy for single-cell perturbation annotation or analysis appropriate to the data. These are different tasks. A pooled viability readout, binding affinity, target inhibition, transcriptome shift and cell count are distinct assay levels.

## Required inputs

An assay table must identify compound identity and salt/form, cell line or donor identity, concentration and units, exposure duration, readout technology/calibration, initial count, matched untreated endpoint count, treated endpoint count, plate/batch, technical replicate and biological replicate. Require a control lineage linking the treated and control wells. Trim identifiers and reject empty/whitespace identifiers, booleans and nonfinite numeric values. Record missing values explicitly; do not invent time-zero counts from endpoint viability or assume a normalized response is a count.

## Workflow

1. State the estimand: growth suppression over a specified exposure interval, rather than binding or clinical sensitivity. Retain GDSC/PRISM release and assay lineage when reusing their summaries. PRISM primary and secondary screens have different designs; a database-reported IC50 is not automatically a GR50.
2. Check background subtraction, linear range of count-equivalent readouts, plate controls, untreated growth and replicate consistency. Review seeding density, confluence, lag and non-exponential growth. Require positive initial count and control endpoint greater than initial count for this endpoint normalization. A non-growing untreated control makes its growth denominator unusable.
3. For valid count-equivalent inputs compute `GR(c) = 2**(log2(Ntreated/N0)/log2(Ncontrol/N0)) - 1`. Values of 1, 0 and below 0 correspond to untreated-like growth, cytostasis and net cell loss in this mathematical definition. Zero treated count has the limiting value -1; flag the detection floor. Retain counts and transformed values together. Do not clip observations to a preferred biological interpretation.
4. Inspect concentration coverage before curve fitting. Keep exposure time, concentration units and replicate structure fixed. Fit a justified dose-response model only with adequate supported concentration range. If GR=0.5 is not crossed in the measured range, report GR50 as outside-range/censored or not estimable; do not extrapolate a precise potency. Keep uncertainty from biological replicates distinct from technical precision.
5. Compare raw relative cell counts and GR, repeat on independent experiments and investigate differences driven by control division rate. For single-cell downstream effects, use pertpy's relevant design rather than treating cells as independent biological replicates. Separate composition shifts from within-cell-type responses.
6. Report model form, fit diagnostics, concentrations, failed fits, control growth, replicate counts and censored endpoints. Preserve raw plate/control provenance and every exclusion reason.

## Outputs and checks

Produce a tidy count-and-response table; control-quality and exclusion ledger; dose-response plots when requested; estimates with units, uncertainty and censoring; and an assay-level interpretation. The small bundled checks cover no effect, cytostasis, cell loss limit, growth denominator, wrong assay level and malformed numbers. They are independent numerical implementations, not native GRmetrics or pertpy runs.

## Boundaries

GR normalization does not remove pharmacokinetic exposure differences, target engagement differences or every assay confounder. Rapid killing independent of cell-cycle progression can retain growth-rate dependence; inspect time-dependent responses rather than assuming universal division-rate invariance. Negative GR does not identify a death mechanism. Neither growth inhibition nor a transcriptomic signature proves a therapeutic window or patient benefit. Missing baseline counts make a GR result unavailable, even when an IC50 table is large. No drug or clinical decisions are supported by these illustrative case.

## Saved references

- [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md) — primary evidence for GRmetrics, counts, phenotype semantics and curve handling.

- [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md).
- [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md).
- [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md).
- [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md).
- [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md).
- [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md).

Source-derived claims and exact passage locators are in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md). Implementation interpretation is separated in [public source metadata](../../../../citations/by-skill/growth-rate-cellular-drug-response.md). The [execution profile](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/cellular-system-controls/SKILL.md) documents the limited checks.

## Bounded task handling

A missing time-zero count blocks a GR calculation, but still permits a source/identity audit, a control-missingness report or interpretation of an explicitly named conventional response metric. Return that bounded result and specify which additional counts would enable GR; do not reconstruct N0 from normalized endpoint viability.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/growth-rate-cellular-drug-response.md)
