---
name: ligand-md-parameter-handoff
description: "Validate a freshly generated ligand MD parameter handoff against approved chemical identity, mapped coordinates, charge and native engine evidence."
---

# Validate a native ligand parameter handoff

Start from an approved chemical graph with explicit protonation, stereochemistry and formal charge. Bind its source, record index and derivative recipe. Keep the original graph and every rejected export. Coordinates and MM partial charges cannot establish an unknown graph or the dominant solution state.

Compare the parameterized MOL2 atom identities, order, connectivity, aromatic/bond orders and mapped coordinates with the approved record. Check total partial charge using an explicit representation tolerance. Retain generation logs and intermediate charge records when a residual appears; a successful charge-generation exit or printed molecular total does not certify the sum of written per-atom charges. Investigate before choosing a revised protocol; do not silently renormalize.

Inspect missing-parameter warnings, generated topology atom/residue coverage and bonded references, then require the intended engine to reopen the exact files. Record the force-field/charge-model versions and applicable solvent/ion settings. Review minimized coordinates independently for finite values, mapped chirality and bond geometry.

Distinguish successful mechanics, minimizer convergence and cross-engine energy agreement. For energy comparison, evaluate exactly the written coordinates with matched boundary conditions, constraints and nonbonded conventions. Preserve a mismatch even when both engines return finite energies. Water in a box with a nonperiodic minimizer is a water-cluster check, not periodic equilibration.

## Bind coordinate artifacts to their stage

Record whether each coordinate artifact is the approved starting geometry, a parameterized export, or a written minimized/restarted state. A file named prepared or ligand does not establish its stage. Match the chosen restart to its exact topology, atom map and native run receipt.

When a producer saves PDB/MOL2 before minimization, keep those files labeled as initial coordinates. Use the matching topology plus written minimized restart for the minimized state. Export any convenience PDB/SDF from that restart into a new, explicitly labeled file; reopen it to check atom identity/order, coordinate precision and chemical correspondence. A PDB coordinate export does not carry an approved bond-order/formal-charge graph.

Preserve initial and minimized artifacts and hashes. A finite export or a capped minimization does not establish minimizer convergence, periodic equilibration or complete protein-complex compatibility.

Use the included ligand readback note for explicit graph/state, atom mapping, charge and coordinate checks. A declared producer retaining atom order does not establish general graph correspondence; coarse geometry is not parameter accuracy. Metals, covalent chemistry and complete protein-complex compatibility need their own evidence.

[public source metadata](../../../../citations/by-skill/ligand-md-parameter-handoff.md) · [Preserved prior revision](SKILL.md)

For any separately selected parameter/coordinate reader, bind the exact source chemical record, MOL2/topology and atom-mapped minimized coordinates to their producing stage. Coordinate arrays need declared units, residue/atom correspondence and restart/topology lineage. Verify graph and producer mapping independently; neither arbitrary record selection nor a permutation alone establishes support. Declare method/precision-specific charge and bond-sanity tolerances, with metal/transition-state and general chemistry limits. No callable parser, absolute-path import, CLI or layout-relative dependency is supplied.

## Release-sensitive decision checks

For an OpenFF route, pin the exact offxml, charge model/version and solvent/ion compatibility as part of chemical preparation. Sage 2.3.0 (2026-01 release) introduces AshGC charges with refitted nonbonded and valence parameters; do not silently substitute a historical AM1-BCC recipe or assume a Toolkit/package update selects the same force field. The 2026.11 force-field package contains Rosemary 3.0.0-rc1 with OPC3/compatible ion parameters; a stable package tag does not make that embedded force field a final release. Keep it an explicitly identified release-candidate alternative pending task-specific validation, and preserve earlier matched parameterizations.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-md-parameter-handoff.md)
