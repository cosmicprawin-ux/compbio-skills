# Receptor-frame pose comparison

Require reference/candidate coordinates in declared units and frames and atom maps justified by chemical identity. Verify maps are bijective over the intended atom selection and that coordinates and mappings are finite and shape-compatible.

If using row vectors, declare a candidate-to-reference transform such as candidate @ rotation + translation. Check rotation dimensions, orthogonality and determinant +1; do not admit a reflection to hide stereochemical error. Apply the same declared frame convention to every compared object and avoid double-transforming coordinates. Compute RMSD only over the approved corresponding atoms after the specified receptor fit. Symmetry mappings and omitted atoms must be explicit.

A numerical frame/coordinate agreement does not establish ligand microstate, binding pose accuracy or affinity. This note specifies checks, not a callable alignment helper.
