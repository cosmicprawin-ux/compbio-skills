---
name: electrostatic-potential-grid-validation
description: "Validate scalar electrostatic maps against producing coordinates and provenance, then check spatial transforms, interpolation and re-export."
---

# Validate an electrostatic potential grid

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Pin solver output, prepared coordinates and parameters. Identify format dialect, order of array axes, spacing, origin, coordinate units and solver-defined potential units. Distinguish placeholder atom records in a grid file from the actual structure.
2. For an APBS multigrid OpenDX regular grid, require nx*ny*nz scalar items and interpret the last, z index as varying fastest, then y, then x. Build positions from origin plus i, j and k times the three delta vectors. A finite-element OpenDX file has a different representation and needs its own reader. Reconstruct the affine transform and validate the voxel count, finiteness, grid centre, and coordinate coverage. For map comparisons, verify matching physical frames and solver settings. Convert coordinate and potential units independently when needed.
3. Sample in-grid positions with an explicitly defined interpolation method and check against an independent implementation. Exercise an analytic anisotropic field and a deliberately off-grid probe.
4. If re-exporting, reopen the output and compare counts, geometry and scalar ordering. Report whether the check covers format and placement, solver convergence, or biological interpretation.

[OpenDX scalar grid specification](https://apbs.readthedocs.io/en/latest/formats/opendx.html)

## Additional decision checks

- For continuum electrostatics and energy bookkeeping, read [public source metadata](../../../../citations/by-skill/electrostatic-potential-grid-validation.md). For PB/GB energies bind charge and radius sources, protonation, dielectric/boundary model, ionic strength, grid coverage and convergence to all partner calculations.
- For figure numerical/semantic verification, read [public source metadata](../../../../citations/by-skill/electrostatic-potential-grid-validation.md). Validate the intended molecular content and quantitative values, not only PNG dimensions or nonblank pixels.

These checks preserve the original native/evidence scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/electrostatic-potential-grid-validation.md)
