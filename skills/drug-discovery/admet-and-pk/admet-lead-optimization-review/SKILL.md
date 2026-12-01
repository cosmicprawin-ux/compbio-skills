---
name: admet-lead-optimization-review
description: "Review measured and predicted ADMET evidence and lead-optimization trade-offs with explicit chemical states, units, assay context, uncertainty and missing properties."
---

# Review ADMET evidence during lead optimization

Define the intended use and the properties that matter for it before comparing compounds. Preserve the original measurements, model outputs and missing fields.

1. Build a compound-by-property evidence table with exact chemical identity, assay/source IDs, endpoint, units, conditions, measurement relation and experimental versus predicted provenance. Match series and conditions before interpreting a trend.
2. Separate aqueous solubility, permeability, metabolic stability, protein binding, clearance and toxicity. A dataset covering one endpoint cannot certify the others. Calculated logP, pH-dependent logD and measured solubility are different quantities.
3. For logS in log10(mol/L), use S_mol/L = 10**logS. Conversion to mg/mL multiplies by molecular weight in g/mol; do not confuse a negative logarithm with a negative linear concentration. Retain chemical state and missing pH/temperature.
4. Use predictions within a documented applicability domain and preserve model/version and uncertainty. Do not present a fitted or source-provided prediction as an independent measurement, or evaluate a model on its training set as external validation.
5. Review potency, selectivity and ADMET trade-offs together. Define objective directions and comparable units before Pareto analysis or a declared weighted score. Keep incomplete compounds in a separate missing-evidence list; do not invent favorable values.
6. Report evidence gaps and experiments that would change a decision. Property heuristics and docking scores do not by themselves nominate a drug candidate.

## Reusable checks

Validate solubility conversions and chemical-form identity explicitly. Define endpoint direction, assay comparability and missingness before a Pareto comparison; a nondominated point under supplied values is not an ADMET prediction or validated selection.

## Applying the evidence to the requested task

Handle a requested single endpoint, unit conversion or documented trade-off directly. Missing other ADMET properties limits the compound-level conclusion; it does not prevent reporting the supported property. Keep logD at its stated pH separate from neutral calculated logP and logS.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/admet-lead-optimization-review.md)
