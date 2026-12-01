---
name: cross-engine-static-energy-comparison
description: "Compare static molecular-mechanics energy components across engines with the same parameters and coordinates and explicit units, constraints and nonbonded conventions."
---

# Compare static energies across simulation engines

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Pin topology, parameters, atom order and coordinates. Use exactly the same coordinate representation in both calculations, including its stored precision. Record parameter conversion and engine versions.
2. Match boundary conditions, cutoffs, electrostatics, switching, long-range corrections, dielectric conventions, 1-4 scaling, restraints and constraints. Choose compatible static terms and explain how each engine groups them.
3. Run single-point energy evaluations before comparing dynamics. Keep bonds, angles, torsions and compatible nonbonded terms separately. Convert units once and retain original values. A total-energy cancellation can conceal a mismatched component.
4. Use more than one snapshot and check a perturbed coordinate case. Report absolute and relative discrepancies alongside the actual output precision. Investigate a failed component before widening tolerances. A validated vacuum profile supports that tested Hamiltonian and engine combination.

## Additional decision checks

- For endpoint mm/pbsa and mm/gbsa interpretation, read [public source metadata](../../../../citations/by-skill/cross-engine-static-energy-comparison.md). Bind endpoint calculations to a matched complex/receptor/ligand topology policy and snapshot selection.
- For coordinate/energy interoperability beyond a vacuum ligand, read [public source metadata](../../../../citations/by-skill/cross-engine-static-energy-comparison.md). At identical coordinates match nonbonded conventions, exclusions, 1-4 scaling, constraints, periodic settings and precision before comparing engines.

These checks preserve the original native/evidence scope.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/cross-engine-static-energy-comparison.md)
