---
name: small-molecule-pose-qa
description: "Validate small-molecule docking poses for chemical-graph identity, stereochemistry, symmetry-corrected RMSD, receptor clashes and internal ligand strain before ranking or MD."
---

# Small-Molecule Docking Pose Quality Assurance

Verify docked ligand poses for preserved chemical identity and chirality, symmetry-corrected heavy-atom RMSD (`spyrmsd`), steric clashes against the receptor, and internal strain before accepting top-ranked hits or starting MD.

## Decision Procedure & Commands

1. **Confirm receptor coordinate frame and chemical identity first:** Docked poses must be compared in the **exact same receptor frame** (never compare ligand RMSD across unaligned apo/holo receptor frames). Verify every pose retains the input connectivity, formal charge, and stereochemistry (`AssignStereochemistryFrom3D`).
2. **Compute symmetry-corrected heavy-atom RMSD (`spyrmsd`) and steric-clash checks:** Naive atom-index RMSD overestimates error on symmetric rings (phenyl, tert-butyl, carboxylate) by `1–3 Å`—always use graph-isomorphism symmetry-corrected RMSD!

```python
import numpy as np
from rdkit import Chem
from spyrmsd import molecule, rmsd

ref = Chem.SDMolSupplier("crystal_ligand.sdf", removeHs=True)[0]
pose = Chem.SDMolSupplier("docked_pose1.sdf", removeHs=True)[0]
# Verify preserved stereochemistry & connectivity from 3D pose coordinates:
Chem.AssignStereochemistryFrom3D(pose)
assert Chem.MolToSmiles(pose, isomericSmiles=True) == Chem.MolToSmiles(ref, isomericSmiles=True)

# Symmetry-corrected heavy-atom RMSD (in-place, no Kabsch alignment, in receptor frame!):
m_ref, m_pose = molecule.Molecule.from_rdkit(ref), molecule.Molecule.from_rdkit(pose)
sym_rmsd = float(rmsd.symmrmsd(m_ref.coordinates, m_pose.coordinates,
                               m_ref.atomicnums, m_pose.atomicnums,
                               m_ref.adjacency_matrix, m_pose.adjacency_matrix))
print(f"symmetry_corrected_RMSD={sym_rmsd:.3f} Å")
```

3. **Check receptor–ligand steric clashes and internal bond/ring geometry:** Run `PoseBusters` (or compute heavy-atom distances against receptor atoms + RDKit bond-length/ring-planarity checks) to catch interpenetrating rings, severe clashes (`d < 0.75 * sum(vdW_radii)`), or high-energy torsional strain.

## Sanity Ranges & Worked Checks

| QA Diagnostic | Acceptable Standard | Failure / Red Flag |
| --- | --- | --- |
| Symmetry-corrected redocking RMSD | **`<= 2.0 Å`** (native pose recovery; `< 1.0 Å` high accuracy) | Naive index RMSD falsely inflates symmetric phenyl/carboxylate errors |
| Chirality & double-bond stereo | `100%` identical to input isomeric SMILES | Flipped `(R)/(S)` or `E/Z` invalidates the docked pose |
| Minimum heavy-atom clash distance | No receptor–ligand heavy-atom overlap `< 0.75 × (r_vdW_i + r_vdW_j)` (approx `< 2.2 Å` non-H-bond) | Severe clashes (`< 1.8 Å`) blow up MD minimization |
| Internal strain / bond lengths | All covalent bonds within `±0.1 Å` of ideal; aromatic rings planar | Distorted ML-docked poses (`DiffDock`/`Boltz`/refined) fail `PoseBusters` |
| Comparison frame | Identical receptor frame (superposed on binding-pocket backbone for cross-docking) | Computing RMSD on unaligned receptors measures translation, not pose error |

## Stop / Reject Conditions

- **Reject** any pose whose 3D-assigned stereochemistry, bond connectivity, or protonation state disagrees with the intended input ligand.
- **Reject** using naive atom-order RMSD on symmetric ligands or claiming redocking success solely from a favorable docking score without visual/geometric clash checks.
- **Stop** before launching FEP or production MD from a pose failing steric-clash or ring-planarity checks (minimize or redock first).

## Acceptance Output

Return receptor/reference frame identity, symmetry-corrected RMSD (`Å`), stereo/connectivity check pass/fail, minimum receptor–ligand heavy-atom contact distance (`Å`), internal geometry/PoseBusters flags, and pass/reject verdict per pose.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/small-molecule-pose-qa.md)
