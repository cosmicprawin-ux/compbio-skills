---
name: namd-system-preparation
description: "Prepare and audit a CHARMM/PSF-based NAMD input bundle with ordered coordinates, parameter files, solvation and explicit periodic cell data."
---

# Prepare a PSF-based NAMD system

1. Start from reviewed protein coordinates. Choose compatible CHARMM topology and parameter files and identify explicit residue aliases, termini, protonation, disulfides and ligand definitions. Keep the original deposit and document any retained components or patches.
2. In psfgen, assign reviewed segments, apply the explicit patches and read coordinates into the same segment and residue mapping. Inspect any guessed coordinates as derived positions. Write the PSF and matching PDB together. An Amber-topology workflow needs its own supported interoperability profile.
3. Build the requested solvent and ion environment with the chosen compatible tools. Record periodic cell basis vectors and origin with their source, or specify the intended nonperiodic boundary conditions.
4. Before using NAMD, check PSF and PDB identity and atom order, parameter coverage, charge, solvent/ion counts and compatible boundary settings. Record the PSF-generation and solvation inputs and tool versions.

## Decisions carried into this core

Inventory retained ligand/cofactor chemistry and covalent patches before selecting topology/parameter definitions; preserve source-to-prepared atom mapping. Never remove unsupported components merely to obtain a PSF. A prepared PSF/PDB readback illustrative case does not demonstrate regeneration, solvation or periodic-cell construction from raw protein input.

Read topology/coordinates together and preserve source/producers. Successful readback is distinct from raw-input regeneration, solvation and periodic-cell construction.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/namd-system-preparation.md)
