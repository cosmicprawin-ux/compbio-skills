---
name: vina-ligand-curation
description: "Inspect a selected small-molecule SDF and verify or export Meeko PDBQT for Vina when chemical identity, formal charge, stereochemistry or source coordinates must be preserved."
---

# Curate and Export a Small-Molecule Ligand for AutoDock Vina

Verify 3D SDF chemical identity, formal charge, hydrogens, and stereochemistry before converting to Meeko `.pdbqt` and auditing round-trip graph and coordinate preservation.

## Decision Procedure & Commands

1. **Verify source SDF before Meeko conversion:** Meeko expects **finite 3D coordinates and explicit hydrogens**—it does not generate 3D conformers or choose biological protonation/tautomer states. Record source SDF SHA-256, record index (never silently pick record 0 of a multi-record SDF), formal charge, isotopes, and stereochemistry.
2. **Convert to `.pdbqt` with pinned Meeko (`>=0.8.0`) and verify round-trip identity + coordinate fidelity:** Note Meeko `0.8.0` adds `NAGL`/`OpenFF` charge options alongside default Gasteiger; pin `--charge_model` explicitly before comparing runs.

```bash
# Convert a single verified 3D+H SDF ligand to PDBQT via Meeko:
mk_prepare_ligand.py -i ligand_3d_H.sdf -o ligand.pdbqt
```

```python
import numpy as np
from rdkit import Chem
from meeko import MoleculePreparation, PDBQTWriterLegacy, RDKitMolCreate

mol = Chem.SDMolSupplier("ligand_3d_H.sdf", removeHs=False)[0]
assert mol is not None and mol.GetConformer().Is3D()
prep = MoleculePreparation()  # pin charge_model / hydrate / macrocycle settings explicitly
setups = prep.prepare(mol)
pdbqt_str, ok, err = PDBQTWriterLegacy.write_string(setups[0])
assert ok, f"Meeko write failed: {err}"
open("ligand.pdbqt", "w").write(pdbqt_str)

# Independent round-trip check: verify graph + heavy-atom coordinates preserved within PDBQT 0.001 Å rounding:
rebuilt = RDKitMolCreate.from_pdbqt_string(pdbqt_str)[0]
assert Chem.MolToSmiles(Chem.RemoveHs(rebuilt), isomericSmiles=True) == Chem.MolToSmiles(Chem.RemoveHs(mol), isomericSmiles=True)
```

3. **Keep partial charges distinct from formal charge:** PDBQT Gasteiger/NAGL partial charges are force-field/scoring parameters; check that their sum matches the intended integer formal charge (`±0.01 e`) and that rotatable-bond counts (`TORSDOF`) match expectations.

## Sanity Ranges & Worked Checks

| Check | Expected Value / Contract | Pitfall / Warning |
| --- | --- | --- |
| Input SDF dimensionality | 3D (`max(|z|) > 1e-3 Å`) + all explicit H atoms | Missing Hs or 2D coordinates produce invalid `.pdbqt` |
| PDBQT coordinate rounding | Max heavy-atom deviation `<= 0.002 Å` vs source SDF | Larger shift signals atom reordering or silent coordinate mutation |
| Formal vs partial charge sum | `|sum(q_partial) - formal_charge| <= 0.02 e` | Mismatch signals dropped protonation state or salt fragment |
| Rotatable bonds (`TORSDOF`) | Typically `<= 10–12` for reliable Vina sampling | `> 15` rotatable bonds severely degrades Vina search convergence |
| Specialized chemistry | Single organic noncovalent ligand | Metal chelators, covalent warheads, and macrocycles need specialized configs |

## Stop / Reject Conditions

- **Reject** passing a multi-record SDF or salt-mixture SDF directly to `mk_prepare_ligand.py` without explicitly selecting one single-component record and recording its identity.
- **Reject** claiming coordinate preservation from graph-only PDBQT reconstruction (compare heavy-atom 3D coordinates against the source SDF explicitly).
- **Stop** before treating a valid `.pdbqt` export as proof of biological protonation, low conformer strain, or binding affinity.

## Acceptance Output

Return unchanged source SDF digest, Meeko/RDKit versions, `charge_model` and preparation settings, formal vs partial charge sum, `TORSDOF` count, round-trip SMILES + heavy-atom coordinate deviation (`Å`), and output `.pdbqt` digest.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/vina-ligand-curation.md)
