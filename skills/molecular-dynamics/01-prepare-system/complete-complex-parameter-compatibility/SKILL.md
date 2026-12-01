---
name: complete-complex-parameter-compatibility
description: "Use when preserving and parameterizing all retained components of a protein-ligand, cofactor or metal-containing system before native MD construction."
---

# Complete complex composition and parameters

Inventory the declared biological assembly and every retained polymer, ligand, cofactor, metal, water and ion. Bind component identity, stoichiometry, exact graph/state, covalent links, alternate conformers and source-to-derived atom mapping. A crystallographic asymmetric unit is not automatically the biological assembly; audit missing neighboring contacts before choosing scope.

Assign compatible protein/ligand/cofactor/water/ion parameter families with explicit versions, charge models, nonbonded conventions and one-four scaling. Check every bond, angle, dihedral and template warning. A geometrically plausible metal site is not an oxidation/spin/coordination model. Use a justified dedicated model or reject missing parameters; do not rename an unsupported site merely to make loading succeed.

Verify native written partial-charge sums against explicit formal targets with representation-aware tolerances. Preserve native intermediates and the rejected export when a residual occurs. A documented roundoff-constrained projection may be a separate labeled derivative only after quantization/source evidence, exact atom/equivalence mapping, bounded per-atom changes and native read-charge verification. Never hide a changed protocol by widening the acceptance threshold.

Compare full versus curated composition before construction. Keep supported retention/exclusion decisions explicit. In the public 1STP case, a neighboring subunit supplies contacts to biotin; the source monomer scope does not certify the whole binding environment. Preserve all retained-water identities through transformations and native reordering.

Return component/parameter coverage, assembly scope, missing chemistry, charge/provenance receipts and valid native artifacts or a reason for rejection. Successful loading and a finite energy do not prove chemical-state correctness or force-field accuracy.

Read [public source metadata](../../../../citations/by-skill/complete-complex-parameter-compatibility.md) for source-specific contracts and tested limitations. Use the separate execution profile for runtime and commands.

## Retained waters across construction stages

Validate declared retained-water identities again after ion placement and solvation, using the actual periodic initial coordinates and residue roles. A water-to-ion replacement can preserve similar counts while deleting an intended water. Derive the periodic atom map explicitly; dry-topology indices cannot be assumed valid after ions or solvent are reordered.

In the tested correction, installed Amber 24 help distinguishes random solvent replacement from addIons2, which treats solvent and solute alike. The accepted construction uses addIons2 on the dry assembly containing retained waters, then solvates. This is an explicit construction constraint, not evidence that the water sites remain occupied at equilibrium. Verify retention rather than assuming the command guarantees it.

For full retained-water requirements, compare every declared source water identity through periodic construction and minimization, not just aggregate counts. Freeze verified initial-state topology indices/mapping and reject any omission or reassignment; a corrected construction cannot retroactively validate a failed predecessor.

Source materials and tools retain their own rights.

## Version and method applicability through 2026-11-29

Record actual parameter/charge files and their digests, not only GAFF2 or an OpenFF family name. Amber documents ABCG2 as a distinct charge option; do not silently relabel old AM1-BCC charges. Official OpenFF releases distinguish Sage 2.3.0 (AshGC charges, refitted parameters, TIP3P co-optimization) from Rosemary 3.0.0-rc1 (protein/small-molecule release candidate with OPC3-compatible water/ions). These are Hamiltonian choices, not interchangeable water or charge defaults; at this cutoff Rosemary rc1 is not stable 3.0.0. Retain older justified parameter families and require a separate compatibility/validation case for a change. [OpenFF release evidence](https://github.com/openforcefield/openff-forcefields/releases).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/complete-complex-parameter-compatibility.md)
