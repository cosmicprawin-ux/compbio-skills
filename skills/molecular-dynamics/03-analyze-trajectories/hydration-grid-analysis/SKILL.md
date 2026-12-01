---
name: hydration-grid-analysis
description: "Audit native CPPTRAJ GIST grid geometry, solvent molecular-center visit counts, density normalization and coordinate/grid translation with explicit sampling limits."
---

# Hydration Grid Analysis

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

## Frame, topology and coordinate contract

Require the exact producing topology, water model/atom names, molecule connectivity, periodic cells and frame/time selection. Distinguish water occupancy geometry from hydration thermodynamics and water-displacement affinity.

Choose and justify the solute reference/frame, including translations, rotations and periodic imaging. A rotating solute with a fixed grid can invalidate site interpretation. Match the chosen GIST implementation's binning point: mass-weighted whole-molecule centers are not oxygen positions. Include the actual atom indices/masses, zero-mass extra points, frame count and voxel ordering/centers in an independent readback.

Record selected source frames and processed coordinates. Whole-molecule imaging precedes grid analysis. A global translation with a matching grid translation should preserve voxel populations and normalized densities.

## Native GIST setup

The documented context used AmberTools24 CPPTRAJ; its historical runtime is recorded in the execution profile. A protein-near water in the first processed frame plus the declared(0.123,0.137,0.151)Å offset defines the fixed grid center; this is not an experimentally assigned binding-site hydration location.

The native command records gridcntr, griddim, gridspacn, temperature, reference density, prefix and output. Preserve actual requested center precision from the input: the human-readable output rounds its coordinates. Repeat after translating all coordinates and the grid by(1,−2,3)Å.

GIST energy/entropy output is collected, but four frames do not support converged entropy, hydration free energies or water-displacement claims. Finite columns alone do not establish physically adequate sampling or validate an energy decomposition.

## Independent molecular-center and density audit

    lower=center−dimensions*spacing/2
    index=floor((molecular_center−lower)/spacing)
    g_O=oxygen_visits_in_voxel/(frames*spacing³*reference_density)
In the archived AmberTools24 profile, the population column counts molecular-center visits, whereas g_O is normalized oxygen-position density. These voxel assignments can differ; audit both separately. Pin the actual build and center-selection mode before applying that convention elsewhere: the reviewed CPPTRAJ source supports COM versus a central-atom nocom route, while AmberHub prose describes oxygen-based population assignment. Resolve this documentation/implementation distinction from the selected source and effective options; the word population alone does not choose the binning point. Population counts are visits, not independent waters or independent samples. Angstrom/nanometer and normalized-versus-absolute-density distinctions must survive export.

Reject wrong frame denominators, reference-density units, grid centers, an undeclared oxygen-versus-COM convention and translated population disagreements. The processed trajectory contains the exact image representation used by GIST; a separately chosen implementation does not invent missing periodic imaging. The test confirms finite native solute-water energy columns but does not independently certify their accuracy.

For later thermodynamic use require equilibration, sufficient independent water observations, solute stability, grid/resolution/window sensitivity, uncertainty and a justified bulk/reference state. Keep zero/low-occupancy voxels visible and avoid ranking water-displacement opportunities from this procedure.

## Additional decision checks

- For hydration dynamics and residence definitions, read [public source metadata](../../../../citations/by-skill/hydration-grid-analysis.md). Define oxygen-distance occupancy, whole-water residue proximity, identity-resolved residence and grid thermodynamics separately.

These checks preserve the original native/evidence scope.

For an independent implementation, provide the producing topology, selected processed coordinates, native GIST output and exact grid/input settings explicitly. Verify its dependencies and actual command or callable before use. Retain the molecular-center and oxygen-density checks above, including the image representation used by the producer.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/hydration-grid-analysis.md)
