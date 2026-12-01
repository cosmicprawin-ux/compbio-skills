---
name: assay-aware-affinity-modeling
description: "Curate and model binding-affinity labels with assay lineage, concentration-regime and equilibration checks; preserve censoring and endpoint distinctions."
---

# Assay-aware binding learning

Require a measurement key linking target construct/sequence, exact ligand form, publication, experiment, assay and endpoint. Retain raw and standardized values, inequality relations, units and modality. Keep pH, temperature, buffer and concentration missingness explicit; do not fill it with plausible conditions.

Keep Kd, Ki, IC50 and EC50 as distinct endpoints. Convert concentration units before a negative-log molar transform and retain censoring rather than turning a bound into an exact target. A kinetic ratio or thermodynamic conversion requires its stated physical assumptions.

## Decide whether a reported Kd supports an equilibrium label

Read [paper-derived decisions](../../../../references/guide-1b3d5c3ea9f9321f.md) before using concentration or timing metadata to qualify labels.

- Require evidence that incubation time was varied or another justified equilibration test was performed. For simple one-step 1:1 binding with one partner in excess, the approach rate depends on free excess-partner concentration and koff. The slow low-concentration end needs attention; Kd alone does not determine the required time. A single-step koff estimate does not cover hidden slow conformational processes.
- Distinguish free from total binding-partner concentration. The simple hyperbola in total concentration is conditional on negligible depletion. Compare the limiting-component concentration with the apparent affinity and inspect concentration-variation controls. Do not call a visually good fit proof of the binding regime.
- A mass-balance quadratic handles depletion for the specified 1:1 model; it does not make Kd identifiable when the titration curve is insensitive to Kd. Preserve uncertainty and seek concentration controls or complementary evidence when tight-binding fits are poorly constrained. Do not apply a universal concentration/Kd cutoff from an illustrative simulation.
- Record the binding-competent fraction and how it was estimated. Nominal total protein need not equal active protein. A titration-based active-fraction estimate itself assumes known stoichiometry and an appropriately characterized other partner.
- Treat no detected signal as an assay-limited observation. Keep the tested range and detection/processing conditions. A quantitative Kd bound needs the applicable detection, equilibrium and activity assumptions; never replace it with Kd=infinity or a universal nonbinder label. Complementary kinetic/equilibrium methods can test artifacts but agreement in one system is not a universal accuracy guarantee.

Do not automatically discard all incomplete legacy records. Return separate qualified, condition-limited and unresolved groups with explicit reasons and usable independent counts for the intended comparison.

## Preserve learning and split controls

Condition encoders only on documented information. Split by measurement lineage/publication and intended target/chemical novelty; remove duplicates and inspect cross-source overlap before fitting. Protect calibration/validation data from final testing. Use chemical-only, protein-only, context-only and context-ablation baselines where relevant.

Check whether context explains a transferable effect or identifies laboratories/datasets. Shuffled-context controls must preserve appropriate grouping. Compare matched endpoints/domains with uncertainty units reflecting independent experiments or papers; report per-assay errors and missing-context coverage. A published preprint design is not evidence that it will improve these data.

Return a measurement audit, conversions/censoring ledger, concentration/equilibration qualification, split ledger and bounded model comparison. The earlier scalar contract checked metadata/numeric validity, not buffer chemistry, biological validity, active fraction or model accuracy.

Use the separate execution package for reproducible artifact handling. [public source metadata](../../../../citations/by-skill/assay-aware-affinity-modeling.md) remain available; their limited smoke checks do not validate a new scientific prediction.

## Portable execution

Use the separately staged [observable-fit-review-execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/scientific-workflows/scientific-analysis/observable-fit-review-execution/SKILL.md) for supplied fit artifacts or [peptide-method-execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/peptide-method-execution/SKILL.md) for QM/learned-potential evidence. These execution skills do not establish the scientific assumptions above.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/assay-aware-affinity-modeling.md)
