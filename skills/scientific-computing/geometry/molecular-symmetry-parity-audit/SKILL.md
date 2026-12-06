---
name: molecular-symmetry-parity-audit
description: "Audit molecular geometric models and RMSD comparisons for rotation, translation, permutation, reflection, chirality and atom-identity contracts."
---

Use this for scientific symmetry specifications or interpretation of molecular geometry checks. Establish the mathematical group and output type before implementing a test; a 3D coordinate tensor alone does not imply SU(3).

1. Record coordinates, units, atom/residue identities, masks, bond graph, stereochemistry, row/column convention and the claimed group. Distinguish a point (translation changes it), displacement/force (translation leaves it unchanged), scalar, pseudoscalar, polar vector and axial vector.
2. Write the expected relation f(g.x)=rho(g)f(x). For invariant outputs rho is the identity. Test proper rotations, translations and jointly permuted identities/features/edges separately. Reflection is an additional parity test, not an interchangeable rigid rotation.
3. For stochastic generators, couple random inputs by the same transformation when mathematically appropriate; otherwise compare distributions with uncertainty. One unmatched random sample cannot diagnose equivariance.
4. For ligand RMSD, establish chemically valid atom mapping before alignment. Permit symmetry permutations only when the graph, element, stereochemistry and chosen protonation/tautomer state allow them. Record which atoms enter the denominator. Keep proper rigid alignment separate from reflection-enabled alignment.
5. Read [method contracts](../../../../references/guide-cf6dfc4d84905614.md), which gives the group table, parity rules and evidence. Return residuals with scale/dtype/tolerance, identity mapping, negative controls and the precise component tested.

Separate analytic rigid-transform/parity checks, native alignment/stereochemistry operations and evaluation of a trained geometric model. Agreement on supplied coordinates does not establish e3nn equivariance or diffusion-generator correctness. Record atom mapping, coordinate units and actual transformation conventions; no earlier coordinate result is bundled.

## Practical result and retained limits

For row-vector positions use Xprime = X R^T + 1 t^T and record the active/passive convention. A proper rotation has determinant +1; reflection is a separate parity operation. The retained ubiquitin mirror aligns near zero only if an improper fit is allowed; its proper-fit RMSD is about 10.69 Angstrom.

Return the tested group/output transformation, chemically allowed permutation map, atom denominator and residual/tolerance. The RDKit control uses 45 atoms including hydrogen, with 23 heavy atoms reported separately; it is not a docking benchmark.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/molecular-symmetry-parity-audit.md)
