---
name: quantum-label-evidence
description: "Select quantum chemistry data families and interpret QM labels, method/basis provenance, force conventions and molecule/conformer overlap."
---

# Quantum Label Evidence

Use this skill to select or interpret documented quantum chemistry labels. Read [resource-selection.md](../../../../references/guide-635a0120a1e98715.md) and the selected primary paper/manual evidence. It does not run calculations or authorize data/model downloads.

QCArchive/QCFractal manages computations and their provenance; completion status and schema compliance do not guarantee quantum accuracy. Preserve record IDs, molecule/geometry identity, specification, program/version, convergence, warnings, charge, multiplicity, method, basis, dispersion, solvent and units.

Choose labels by meaning. QM9 is a small-molecule equilibrium benchmark. SPICE includes diverse non-equilibrium conformations, dimers, peptides and force/energy labels; releases differ. QMugs combines GFN2-xTB optimized geometries with properties at both xTB and DFT levels; do not call every geometry DFT-optimized.

PubChemQC includes distinct method/release collections; the B3LYP//PM6 notation identifies electronic evaluation and geometry levels separately. ANI-1x and ANI-1ccx have different reference levels and coverage, with missing higher-level labels possible. GEOM provides generated conformer ensembles and weights; they are not measured solution populations.

DES370K concerns dimer interaction energies, and DES5M uses a learned SNS-MP2 approach; do not call them equivalent to total electronic energies or macroscopic binding free energies.

Exclude failed or unconverged calculations under a declared policy before counting usable labels. For example, the official PubChemQC B3LYP//PM6 notes state that version1.0.0 included unconverged SCF results and that its 1.0.1 database removed them; file availability alone is not convergence evidence.

Keep total energy, formation/atom-referenced energy, relative conformer energy and interaction energy separate. Compare quantities only after defining units, zero/reference and consistent chemistry. A gradient is +∂E/∂R; a force is −∂E/∂R. Convert both energy and length units when changing force/gradient units. Preserve counterpoise, monomer geometry and basis extrapolation conventions for interaction labels.

Group conformers by molecule and parent data origin; account for shared QM9/ChEMBL/PubChem inputs and SPICE/DES reuse. Use molecule/scaffold/chemistry and source-aware splits appropriate to the question. Headline conformer counts are not independent compounds or usable force-labelled observations.

Return a label compatibility table and explicit exclusions/unknowns. Gas-phase electronic energies, solvent-dependent thermodynamic free energies and experimental affinity are not interchangeable labels. Route measured hydration or thermophysical quantities to thermophysical-reference-evidence.

## Applying the evidence to the requested task

A unit, reference-energy or force-sign audit can finish on the supplied records without a new QM calculation. Preserve missing higher-level labels and molecule/conformer grouping. For QM9 source scope, use the QM9 subsection or primary paper; the neighboring QM7 section's counts/heavy-atom limits are not QM9 evidence.

## Release-sensitive applicability review (2026-11-29)

Consider documented OMol25/FAIR molecular-model resources when their molecular size, elements, charge/spin states, geometries and reference calculations match the requested task. Preserve QM9 as a small-molecule equilibrium benchmark and other frozen collections for their declared roles. Newer broader data are an alternative, not automatically independent validation or a drop-in source of comparable labels.

Bind each label/model to its exact task, reference functional/dispersion/basis and release; record overlap with training/evaluation cohorts before interpreting a newer model's result. This note adds no data mirror, weight download or native model validation.

Sources: [official source 1](https://raw.githubusercontent.com/facebookresearch/fairchem/fc9c33b717e4bd9fb04d5fca149fd6beca10728f/docs/core/uma_changelog.md) · [official source 2](https://raw.githubusercontent.com/facebookresearch/fairchem/5df436560d9c7fea427026b95e32f9b77c162caa/docs/molecules/models.md)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/quantum-label-evidence.md)
