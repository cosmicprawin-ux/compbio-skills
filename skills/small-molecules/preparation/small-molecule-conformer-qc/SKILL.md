---
name: small-molecule-conformer-qc
description: "Generate a bounded 3D conformer set for a checked small molecule and verify the geometry and chemical identity on SDF readback."
---

# Generate and Audit 3D Small-Molecule Conformers

Generate deterministic RDKit 3D conformers (`ETKDGv3`) from verified isomeric input, optionally minimize with MMFF94s/UFF, and validate coordinates, chirality, ring geometry, and SDF readback.

## Decision Procedure & Commands

1. **Pin input identity, RDKit version, and embedding parameters:** Start from one verified protonation/tautomer state with explicit stereochemistry and explicit hydrogens (`Chem.AddHs`). Pin RDKit release and embedding parameters explicitly (note: RDKit `2026.09.x` adds beta `ETKDGv4` and updated symmetrized ring perception as distinct options—record exact version and parameter object before comparing runs).
2. **Generate seeded conformers, filter by RMSD/energy, and verify stereochemistry on SDF readback:**

```python
from rdkit import Chem
from rdkit.Chem import AllChem

mol = Chem.AddHs(Chem.MolFromSmiles("C[C@H](O)C(=O)O"))
ref_smi = Chem.MolToSmiles(Chem.RemoveHs(mol), isomericSmiles=True)
params = AllChem.ETKDGv3()
params.randomSeed = 42
params.pruneRmsThresh = 0.5  # Å heavy-atom pruning
cids = list(AllChem.EmbedMultipleConfs(mol, numConfs=20, params=params))
assert len(cids) > 0, "Conformer embedding failed"
res = AllChem.MMFFOptimizeMoleculeConfs(mol, mmffVariant="MMFF94s", maxIters=500)  # (not_conv, energy_kcal)

writer = Chem.SDWriter("conformers.sdf")
for cid in cids:
    writer.write(mol, confId=cid)
writer.close()

# Readback check: confirm 3D coordinates, finiteness, and preserved stereochemistry from 3D coordinates:
for m in Chem.SDMolSupplier("conformers.sdf", removeHs=False):
    assert m is not None and m.GetConformer().Is3D()
    Chem.AssignStereochemistryFrom3D(m)
    assert Chem.MolToSmiles(Chem.RemoveHs(m), isomericSmiles=True) == ref_smi
```

3. **Handle difficult chemistry explicitly:** For macrocycles, bridged rings, or flexible polyamines, check `not_conv == 0`, inspect MMFF94s relative energies (`ΔE`), and verify coordinate-derived stereochemistry (`AssignStereochemistryFrom3D`) rather than trusting 2D header flags (an SDF header can say `2D` despite nonzero `Z` coordinates—inspect actual `Z` span!).

## Sanity Ranges & Worked Checks

| Check | Expected Value / Target | Failure / Warning |
| --- | --- | --- |
| Explicit hydrogens | `Chem.AddHs(mol)` BEFORE `EmbedMultipleConfs` | Embedding without Hs yields distorted tetrahedral/ring geometry |
| `Is3D()` & `Z`-coordinate span | `True` and `max(|z|) > 1e-3 Å` for non-planar molecules | Flat `z == 0` indicates failed 2D export |
| Stereo round-trip | `AssignStereochemistryFrom3D(m)` matches `ref_smi` exactly | Chiral inversion during embedding/minimization corrupts ligand identity |
| MMFF94s convergence (`not_conv`) | `0` (converged); `1` (hit `maxIters`), `-1` (missing MMFF params -> fallback UFF) | Unchecked `-1` leaves unminimized strained coordinates silently |
| Pruning RMSD (`pruneRmsThresh`) | `0.25–0.5 Å` (drug-like); keep `10–50` diverse conformers | Single conformer cannot represent flexible ligand ensembles |

## Stop / Reject Conditions

- **Reject** conformers whose 3D-assigned stereochemistry (`AssignStereochemistryFrom3D`) disagrees with the declared input isomeric SMILES.
- **Reject** assuming generated gas-phase/MMFF94s conformers represent bound bioactive poses or solution Boltzmann populations.
- **Stop** if `MMFFOptimizeMoleculeConfs` returns `-1` (unsupported atom types, e.g., boron/metals/unusual hypervalent states) without switching to a documented force field or QM optimization.

## Acceptance Output

Return input isomeric SMILES & digest, RDKit version, embedding method/seed (`ETKDGv3`), force field (`MMFF94s`/`UFF`), generated vs converged conformer counts, 3D-stereo readback pass/fail, energy range (`kcal/mol`), and output SDF digest.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/small-molecule-conformer-qc.md)
