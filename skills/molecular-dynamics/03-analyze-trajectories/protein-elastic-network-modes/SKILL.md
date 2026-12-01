---
name: protein-elastic-network-modes
description: "Verify a coarse protein elastic-network normal-mode model with mapped nodes, connectivity checks, rigid-motion null modes and invariant eigenspectra."
---

# Verify protein elastic-network modes

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Select the biological coordinate model and a stable node mapping. Preserve chain, residue, insertion code and alternate-site choices. Record the node convention, distance cutoff and spring weights. Check missing segments and spatial contacts between chains.
2. Build the network on the chosen coordinates and inspect its connected components. A connected graph may still admit extra floppy modes, so inspect the Hessian null space as well. Coincident nodes need an explicit policy before forming normalized spring directions.
3. For a free three-dimensional anisotropic network, test the translation and rotation vectors against the Hessian and verify the expected six rigid-body modes for a mechanically rigid model. Check symmetry, nonnegative spectrum within numerical tolerance, orthonormal eigenvectors and eigenpair residuals.
4. Compare spectra after rigid translation and rotation. Track cutoff sensitivity and uncertain nodes before interpreting low-frequency deformations. Eigenvalues of a uniform-spring model use model units. Calibrated physical frequencies or timescales require the corresponding mass, force and dynamical assumptions.

## Execution and evidence

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-elastic-network-modes.md)
