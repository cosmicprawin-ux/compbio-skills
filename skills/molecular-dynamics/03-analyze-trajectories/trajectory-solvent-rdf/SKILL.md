---
name: trajectory-solvent-rdf
description: "Check solvent radial distribution and coordination counts from periodic trajectories. Use for solute–water shell selections, RDF normalization, and independent minimum-image checks."
---

# Check a solvent radial distribution function

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Resolve the producing topology and each frame's box. Record reference and solvent selections at the atom or molecular-center level. With oxygen sites, confirm one selected oxygen per water and check that solvent and reference selections are disjoint.
2. Record periodic imaging, the distance unit, the frame interval, the bin width, and a cutoff supported by the shortest relevant box dimension. For skewed cells, use full cell vectors to compute minimum-image distances.
3. Use GROMACS to export both the dimensionless RDF and the cumulative coordination count. Verify cumulative values against explicit pair counts at the native bin edges. Compare periodic and nonperiodic distances on a boundary-sensitive illustrative case and confirm that translating the entire solute by a lattice vector leaves the periodic profile unchanged.
4. For scientific interpretation, use a defined equilibrated interval, justify any shell cutoff, and check variation across time blocks or independent runs. A single snapshot can verify selections, units, and geometry.

[Native GROMACS RDF and coordination options](https://manual.gromacs.org/2025.1/onlinehelp/gmx-rdf.html)

## Additional decision checks

- For hydration dynamics and residence definitions, read [public source metadata](../../../../citations/by-skill/trajectory-solvent-rdf.md). Define oxygen-distance occupancy, whole-water residue proximity, identity-resolved residence and grid thermodynamics separately.

These checks preserve the original native/evidence scope.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-solvent-rdf.md)
