---
name: check-strenda-reporting-completeness
description: "Check enzyme-assay and kinetic-model reporting against STRENDA Level 1A and 1B, flag missing conditions and distinguish formal completeness from scientific validity or an official STRENDA DB validation."
---

# Check STRENDA reporting completeness

Read [public source metadata](../../../../citations/by-skill/check-strenda-reporting-completeness.md) (C01–C04, C11). Use the captured Level 1A/1B version 1.8 (30 November 2021) as a named reference version; Level 2 on the page is a preliminary draft. The original STRENDA DB paper is DOI 10.1111/febs.14427 (2018), not a 2026 release. The captured current official project description confirms its guideline-based submission checks and publication-dependent public availability. It does not establish that the live service currently works.

Check the actual methods, supplementary material and supplied data rather than checking whether a heading exists. For each field record present/partial/absent/not applicable, its exact source passage, units and unresolved ambiguity.

Level 1A: identity/source, sequence/accession, organism/strain, isoenzyme, subunits and enzyme preparation/purity/construct/PTMs; balanced measured reaction and direction; assay type and readout, coupled components and stopping method; pH including how/at what temperature measured, temperature and non-atmospheric pressure; buffer/counter-ion, salts, cofactors, other components, concentrations/ranges and enzyme amount/basis. Keep storage conditions separate from assay conditions.

Level 1B: independent repeats and what changed, precision and error definition, subunit/oligomer basis, kinetic equation and varied/fixed variables, operational meaning of every parameter, units, fit method/software, fit quality/alternatives, co-substrate parameters and inhibition context. For inhibition preserve time dependence and reversibility; IC50 alone is not a universal Ki. For equilibrium results preserve reaction direction, apparent versus chemical constant and biochemical convention. For undetectable activity require a detection limit instead of assigning zero.

Separate missingness from contradictions. An enzyme concentration in mg/mL can meet a mass-reporting description while remaining insufficient to derive kcat. A complete form can still contain incorrect units, a poor fit, an unsuitable rate law or an erroneous construct. Report scientific validity as unassessed unless separately evaluated from evidence. Never issue a STRENDA Registry Number or imply official validation. A checklist covers only its explicitly declared reporting fields; an empty missing list cannot establish full STRENDA compliance.

Return a field-by-field evidence/gap table and the minimum clarifications needed to interpret the reported parameters. Preserve manuscript/experiment/dataset and source lineage. If EnzymeML is supplied, identify its version and retain measurements, conditions, model and parameters separately; a serialized file does not itself prove that the underlying experiment or model is correct. No account creation or submission is implied by this review.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/check-strenda-reporting-completeness.md)
