---
name: force-energy-gradient-validation
description: "Verify molecular-mechanics forces against negative finite-difference energy gradients with matched coordinates, units, force groups and step-size sensitivity."
---

# Validate forces against energy gradients

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Pin parameters, atom order, coordinate precision and boundary conditions. Record constraints, restraints, virtual sites and force groups. Finite differences must vary the intended independent coordinates under the same Hamiltonian.
2. Calculate native forces and the corresponding potential energies at positive and negative coordinate perturbations. Use the central difference F = −[U(x+h)−U(x−h)]/(2h) with explicit length and energy units.
3. Test at least two meaningful step sizes to expose truncation or numerical cancellation. Compare components and total forces, inspect the largest residual with its atom and direction, and retain enough precision to interpret the result.
4. Check translation-invariant internal systems for near-zero net force. Test sign and unit handling, and verify distinct snapshots. A numerical gradient agreement supports implementation consistency for the tested potential. Accuracy of its physical model and stability of integration require separate evidence.

## Additional decision checks

- For coordinate/energy interoperability beyond a vacuum ligand, read [public source metadata](../../../../citations/by-skill/force-energy-gradient-validation.md). At identical coordinates match nonbonded conventions, exclusions, 1-4 scaling, constraints, periodic settings and precision before comparing engines.

These checks preserve the original native/evidence scope.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/force-energy-gradient-validation.md)
