---
name: solubility-and-physical-state-review
description: "Review small-molecule solubility and physical-state evidence, distinguishing intrinsic, equilibrium, apparent and kinetic endpoints, ionization, solid forms, precipitation and aggregation."
---

# Review solubility and physical behavior

Use for interpreting measured or predicted solubility and concentration-dependent physical behavior of small molecules. This is computational evidence review, not a formulation recipe or laboratory SOP. Read [endpoint and inference rules](../../../../references/guide-32256525984f0d67.md) for the relevant distinctions and conditional equations.

Establish the decision: comparing condition-matched solubility, checking assay exposure, or assessing a prediction. Keep exact chemical identity, salt/free form, stereochemistry, hydration/solvation and source IDs. Preserve the submitted structure and the identity/mass basis used for conversions; route uncertain state assignment to `ligand-protonation-and-tautomers` and descriptor calculation to `ligand-physicochemical-descriptors` (see the [source metadata](../../../../citations/by-skill/solubility-and-physical-state-review.md)).

Classify what was actually measured before comparing numbers. Intrinsic solubility is the un-ionized species concentration at equilibrium with a specified solid phase. Equilibrium total solubility can include ionized species. Kinetic measurements depend on the delivery, observation time and precipitation endpoint. Apparent solubility is operational: require the source's definition of what the analytical method counts. Missing method details remain unknown; a database label `logS` alone does not identify these endpoints.

Build condition-matched evidence rows with original value/relation/units, pH at equilibration, temperature, medium and additives, time, starting and residual solid characterization, separation/detection method and experimental versus predicted provenance. Do not infer equilibrium merely from a clear solution, a long incubation, or a method name. A plateau, approach from different initial conditions and documented residual phase can strengthen evidence, but do not invent observations.

Interpret pH/pKa, solid-state and time effects together. Salt introduction can change pH, supersaturate a solution and lead to free-form precipitation or phase conversion. Polymorphs, amorphous forms, hydrates, solvates and cocrystals require their own context. Compare supersaturation to a stated equilibrium reference at matching conditions; a nominal stock concentration is not measured dissolved concentration.

Separate solubilized total concentration, free monomer, colloidal aggregation and visible precipitation. DMSO, surfactants and complexants can alter both the measured endpoint and assay behavior. Particles, loss after filtration, detergent sensitivity and concentration dependence are evidence to weigh with controls; none alone identifies a universal mechanism. Route biological artifact interpretation to `assay-interference-review`.

For a prediction, require its target endpoint, chemical-state policy, conditions, model/version and applicability limits. A hydration/solvation free energy alone omits the solid-state contribution to crystalline solubility. Direct coexistence/chemical-potential methods or complete thermodynamic cycles need consistent phases, standard states and approximations. Do not replace missing solid-state evidence with calculated logP or a structural-alert result. Route underlying reference-property conventions to `thermophysical-reference-evidence` and benchmark labels/leakage to `admet-label-curation`.

Return an endpoint/condition compatibility table, supported conclusion, alternatives, missing evidence and the smallest discriminating follow-up suited to the user's question. No universal concentration cutoff or solubility-based candidate ranking is implied. A supported unit conversion or limited assay-exposure review can finish with its scope stated.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/solubility-and-physical-state-review.md)
