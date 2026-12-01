---
name: absolute-binding-restraint-validation
description: "Validate ABFE restraint geometry, correction eligibility, approximation and signed standard-state accounting."
---

# Validate ABFE restraint geometry, correction eligibility, approximation and signed standard-state accounting

Begin with ligand/receptor identity, the complete binding cycle and explicit attach/release/decoupling directions. Match chemistry, parameters and charge handling in complex and solvent legs. Do not treat a correction or a static endpoint energy as a binding affinity.

For the six-coordinate Boresch expression, identify three mapped receptor and three ligand anchors and exactly one distance, two angles and three dihedrals. Measure the reference geometry and fluctuations. Retain the frozen collinearity, rigid-displacement, wrapped-torsion and native-versus-independent-energy checks; avoid floppy anchors that poorly define orientation.

Check mathematical eligibility before evaluating the convenient formula. In the decoupled restrained reference, the six external coordinates must factor from receptor and ligand internal terms. Extra position/RMSD/internal restraints, multiple cross-links or differing endpoint interactions need separate free-energy accounting. A seventh restraint cannot be silently included in the six-coordinate correction (MD-R01).

Write the potential convention U=K/2(ξ−ξ0)^2 and use radians for angular integrals. With molar energies use RT. The restraint integral Zr contains r² sinθA sinθB Jacobians. The harmonic rigid-rotator approximation replaces these by reference values; weak localization or near-singular angles warrants the corresponding finite-domain integrals rather than an asserted universal tolerance. For a release path use −RT ln(8π²V°/Zr) under these assumptions; attachment has the opposite sign. Record V° and symmetry/alternative-pose conventions and include the remaining cycle terms (MD-R02).

Return mapped anchors/potential definitions, correction eligibility, units and signs, harmonic-versus-integral comparison when applicable, standard state, symmetry assumptions and native/static versus sampling evidence. The inherited T4-lysozyme static illustrative case validates only its stated mechanics.

[public source metadata](../../../../citations/by-skill/absolute-binding-restraint-validation.md) · [public source metadata](../../../../citations/by-skill/absolute-binding-restraint-validation.md) · [Portable numerical controls](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/ensemble-numerical-controls/SKILL.md)

## Decisions carried into this core

For 1 M the standard volume is about 1.66054 nm³ per molecule. Convert consistently with restraint distance/energy units, verify coupled/decoupled endpoint definitions independently and preserve intramolecular/periodic charge policy. Static restraint/endpoint arithmetic cannot supply solvent/complex sampling, overlap, repeat or convergence evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/absolute-binding-restraint-validation.md)
