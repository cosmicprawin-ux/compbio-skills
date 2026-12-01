---
name: trajectory-pca
description: "Compute and verify Cartesian PCA on molecular trajectories with an explicit alignment reference, atom order, covariance normalization and sampling scope."
---

# Verify Cartesian PCA on a trajectory

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Match the trajectory to its producing topology and validate the cell and imaging. Record the fitting and measurement atom sets and reference. Remove rigid-body translation and rotation before computing internal-coordinate covariance.
2. Center every aligned coordinate variable across the selected frames. State mass weighting and the covariance denominator. For an unweighted population covariance, divide squared singular values by the frame count. Verify the trace and the rank bound of frames minus one.
3. Cross-check eigenvalues using an independent implementation. Eigenvector signs are arbitrary, and near-degenerate modes may rotate within their subspace. Compare an appropriate subspace or sign-aligned projection when validating the modes themselves.
4. Save atom order, explained variance and frame-indexed projections. Include a translation or imaging control. Assess stability across time blocks or independent trajectories before interpreting a mode as a reproducible motion.

## Execution and evidence

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-pca.md)
