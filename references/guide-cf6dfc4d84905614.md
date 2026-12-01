<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Group and identity contracts

For row-vector positions X, use Xprime=X R^T+1 t^T. Use a proper orthogonal R with det(R)=+1 for physical rigid rotations. State active/passive convention; frames transform by a global left action under the corresponding column-vector convention.

| Group | Elements and action | Molecular interpretation |
|---|---|---|
| SO(3) | Real orthogonal 3x3 matrices, determinant +1, dimension 3 | Proper rotations |
| SE(3) | SO(3) semidirect translations, dimension 6 | Orientation-preserving rigid motions |
| O(3) | Real orthogonal matrices, determinant +/-1 | Rotations and improper transformations; no translations |
| E(3) | O(3) semidirect translations | Includes mirrors and rigid motions |
| SU(3) | Complex unitary 3x3 matrices, determinant 1, dimension 8 | Different Lie group; not a synonym for 3D Euclidean molecular symmetry |

SU(2), rather than SU(3), double covers SO(3). Brian Hall gives the matrix-group definitions and covering-group treatment in [author lecture notes](../citations/by-skill/molecular-symmetry-parity-audit.md), chapters2,3,5. Do not infer SU(3) from a three-coordinate tensor or from the letters SE(3).

An O(3)-even scalar is unchanged by inversion. A pseudoscalar changes sign under improper transforms; a polar vector follows Qv; an axial vector follows det(Q)Qv. A signed tetrahedral volume is invariant under SE(3) and changes sign under reflection. Distances alone identify a shape with its mirror image. An E(3)-equivariant representation does not by itself establish a usable enantiomer-discriminating readout; examine parity, chiral inputs and target transformation. A model may be equivariant under reflections while retaining odd-parity channels.

EGNNs in [public source metadata](../citations/by-skill/molecular-symmetry-parity-audit.md), sections2–3, explicitly include rotations/reflections/translations/permutations. [e3nn Geiger/Smidt](../citations/by-skill/molecular-symmetry-parity-audit.md), [irreps manual](../citations/by-skill/molecular-symmetry-parity-audit.md) and [skill decision checks](../skills/scientific-computing/geometry/molecular-symmetry-parity-audit/SKILL.md) identify l and inversion parity; e.g.0e scalar,0o pseudoscalar,1o polar vector,1e axial vector. e3nn O(3) primitives do not automatically supply translation handling or valid chemical graph construction for an entire pipeline.

A graph relabeling permutes coordinates, features, masks, atom identities and both edge-index axes consistently. It does not permit arbitrary residue shuffling that changes polymer connectivity, nor permutation of different elements. Reconstruct topology and chain breaks after any remapping.

For exact stereochemical coordinate comparison, forbid reflections. A distance-only description or an improper fit can hide a mirror. If using RDKit AlignMol/GetBestRMS, inspect approved atom mappings and symmetry enumeration cost, cap matches where appropriate and preserve the actual returned map. Hydrogen permutations can expand the search. A small fitted residual is numerical agreement, not docking-pose accuracy.
