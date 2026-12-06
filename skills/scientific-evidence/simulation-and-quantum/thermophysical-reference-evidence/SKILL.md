---
name: thermophysical-reference-evidence
description: "Interpret FreeSolv, SAMPL, ThermoML, NIST WebBook and CCCBDB property evidence using endpoint, standard state, conditions and experimental/computed provenance."
---

# Thermophysical Reference Evidence

Use this skill when selecting measured thermodynamic reference data or interpreting hydration, challenge or reference-property labels. Read [resource selection](../../../../references/guide-7fc4f42f5a539dd4.md) for the applicable resource-specific meanings and source records.

FreeSolv includes experimental and calculated hydration free energies with references and corrections. Keep those columns separate. Preserve release/version, molecule identity/protonation, original measurement source, units, sign, uncertainty and curation notes. Its calculated values reflect a specified force-field/water/charge protocol and are not additional experiments.

SAMPL is a series of blind prediction challenges, not one homogeneous endpoint database. Distinguish hydration free energy, host–guest binding, partitioning, protonation and other challenge types; preserve challenge/round, molecule/host form, solution conditions, submission method and reference measurement. Separate pre-reveal predictions from post-reveal analysis or fitted models.

ThermoML stores experimental thermophysical/thermochemical data with rich metadata. NIST states values and metadata were checked for completeness and accuracy of representation, but not critically evaluated. Do not equate archive curation with a universal reference-quality guarantee. NIST WebBook compiles diverse property types; CCCBDB separates experimental and calculated fields.

Keep original references and property-specific evaluation notes.

Before merging values specify the physical quantity, phase/solvent, temperature, pressure, composition, concentration/standard-state convention, species/protonation/tautomer, unit and uncertainty meaning. Enthalpy, internal energy, electronic energy and Gibbs free energy are different endpoints.

Hydration/transfer free energy changes with its standard-state definition; do not silently apply a correction without deriving the convention and documenting its sign.

Keep original reported values and provenance alongside any justified conversion. Shared literature measurements appearing in multiple resources count once. Missing uncertainty is unknown, not zero. Return an endpoint compatibility table, source lineage and explicit unresolved conventions.

Route quantum electronic labels to quantum-label-evidence and quantitative binding/stability assay evidence to the dedicated track.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/thermophysical-reference-evidence.md)
