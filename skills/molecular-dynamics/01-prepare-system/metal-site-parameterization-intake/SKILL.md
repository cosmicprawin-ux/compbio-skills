---
name: metal-site-parameterization-intake
description: "Choose and document a chemically justified metal-site parameter route after donor auditing, before topology construction or parameter fitting."
---

# Metal-site parameterization intake

Use after [metal-coordination-audit](../../../structural-biology/chemical-preparation/metal-coordination-audit/SKILL.md).

This skill turns an audited site into a bounded model specification; it does not infer an oxidation state from a residue name or supply parameters for arbitrary metals.

1. Bind the full source assembly, occupied conformers, symmetry-resolved donors, coordinating waters and source-to-derived atom map. Explain every missing donor.
   For the inherited 1HCK case, the export lost HOH503 O from six annotated Mg–O contacts: recover the intended atom or explicitly change the modeled site before parameter intake.
   Do not fit the five-donor export as if it retained the original site.
2. Record metal element, oxidation state and evidence, spin/multiplicity where relevant, each donor's protonation/tautomer, ligand/cofactor graph and charge, and whether exchange, redox, bond formation or only a fixed coordination environment is the intended observable.
   Keep competing chemical states separate when evidence cannot choose one. Geometric audit success does not resolve them.
3. Select a route conditionally using [model routes](../../../../references/guide-357f24107c63b6e8.md). For an aqueous/mobile ion, inspect an exact water-matched nonbonded parameter set and its fitted targets.
   For a justified fixed metal center, a bonded MCPB.py workflow is a candidate, requiring explicit cluster, charge/spin, QM/Hessian/ESP provenance and bonded-term review.
   A bonded topology commits to the chosen coordination connectivity. A reaction or oxidation-state change requires a different validated method; classical topology loading cannot establish reactive capability.
4. Bind the selected parameter files, versions/hashes, water/ion models, target engine and nonbonded conventions.
   For 12-6-4, require the additional C4 interaction terms in the exported topology and support in the target engine; a 12-6 topology with a renamed model is insufficient.
   Review metal–ligand cross interactions and any bespoke charge refit, not just the metal atom's LJ constants.
5. Hand off a site-specific specification: chemical-state alternatives and evidence; donor/atom map; chosen and rejected models with reasons; cluster boundaries/caps and charge targets if fitting is proposed; required source artifacts; missing terms; and a prospective validation plan matched to the intended observable.
   Mark unresolved state, absent parameters or missing engine capability as blocked.
   Otherwise mark only eligible for native verification.

Native verification, when separately authorized, must check final atom/bond/charge readback, model-specific terms, retained donors/waters after all construction stages, finite energies and appropriate structural/thermodynamic evidence.

No universal distance, charge, stability or accuracy threshold is supplied here. Water-model or protocol changes require renewed applicability review.

This documentation adds no parameter fits, QM, simulation, installations or native efficacy evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/metal-site-parameterization-intake.md)
