---
name: pocket-cavity-geometry
description: "Measure a defined protein pocket or local cavity region with explicit obstacle, probe, grid and connectivity assumptions and sensitivity checks."
---

# Review pocket and cavity geometry

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Pin the structure, conformer, assembly and site definition. For a ligand-defined site, record the ligand selection and retained metals or cofactors. State how waters, alternate sites, missing residues and unresolved side chains affect the obstacle model.
2. Define the region, grid spacing, atomic radii and probe radius. Distinguish space available to probe centers from space occupied by a ligand. A user-defined inclusion region may cross an opening to bulk solvent, so identify the boundary and any enclosed-volume claim explicitly.
3. Calculate excluded and accessible grid points with consistent length units. Inspect connected components and their response to grid refinement. Compare the main component and small isolated fragments separately when resolution changes connectivity.
4. Verify an analytical geometry control, explicit distance checks and translation invariance. Report the chosen region, tested spacings, volume sensitivity and coordinate export with the value. Binding affinity or druggability requires additional evidence.

## Execution and evidence

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pocket-cavity-geometry.md)
