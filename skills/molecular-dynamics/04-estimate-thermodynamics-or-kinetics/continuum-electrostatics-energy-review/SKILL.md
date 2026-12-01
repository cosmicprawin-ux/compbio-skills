---
name: continuum-electrostatics-energy-review
description: "Use to review PB/GB partner energies and grid provenance without conflating energy differences with binding free energy."
---

# Review continuum-electrostatics energy bookkeeping

## Decision procedure

Inventory charge/radius source, protonation and component definitions before comparing solver outputs. Bind solvent/protein dielectric, ionic strength, boundary conditions, focusing/grid coverage and convergence to the complex and both partner calculations. Preserve solver-native units until their producing definition is established.

Check each reported difference against complex minus the same two partners, retaining component names and exact source columns. Arithmetic agreement is an accounting check; it does not establish consistent settings, entropy, ensemble treatment or a complete binding cycle.

For MM/PBSA or MM/GBSA also declare the snapshot and single-versus-multiple trajectory policy, topology compatibility, omitted terms and uncertainty unit. Refuse a physical-unit conversion when the source columns do not declare units; record the required producer log instead.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://ambermd.org/Manuals.php](https://ambermd.org/Manuals.php)

Source instructions, data, model weights and scientific evidence retain their own rights and validation boundaries.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/continuum-electrostatics-energy-review.md)
