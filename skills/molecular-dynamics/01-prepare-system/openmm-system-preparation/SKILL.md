---
name: openmm-system-preparation
description: "Prepare an OpenMM solvated or implicit-solvent System with PDBFixer repair, pH-explicit hydrogens, matched force-field XMLs, ionic strength and serialized topology verification."
---

# Prepare an OpenMM Molecular System

Build and serialize a reproducible OpenMM `System` (`system.xml` + prepared coordinates) with explicit missing-atom/loop repair, `pH`-controlled protonation, matched force-field/water XMLs, and net-charge verification.

## Decision Procedure & Commands

1. **Audit raw structure before calling PDBFixer:** Record input PDB/mmCIF digest, chains, ligands/cofactors, alternate locations, and missing loops. PDBFixer repairs missing heavy atoms and short loops, but long missing domains (`>10–15` residues) or catalytic loops should be modeled deliberately rather than accepted blindly.
2. **Repair coordinates, add `pH`-specific hydrogens, and solvate with matched XMLs:** Always pair protein force-field XML with its validated water model (e.g., `amber14-all.xml` + `amber14/tip3pfb.xml` or `charmm36.xml` + `charmm36/water.xml`; for implicit solvent, `amber14-all.xml` + `implicit/gbn2.xml` with `NoCutoff`).

```python
import openmm as mm
from openmm import app, unit
from pdbfixer import PDBFixer

fixer = PDBFixer(filename="input.pdb")
fixer.findMissingResidues(); fixer.findNonstandardResidues(); fixer.replaceNonstandardResidues()
fixer.removeHeterogens(keepWater=False)      # review ligands/metals explicitly before removing!
fixer.findMissingAtoms(); fixer.addMissingAtoms()
fixer.addMissingHydrogens(pH=7.4)

ff = app.ForceField("amber14-all.xml", "amber14/tip3pfb.xml")
modeller = app.Modeller(fixer.topology, fixer.positions)
modeller.addSolvent(ff, model="tip3p", padding=1.0 * unit.nanometer, ionicStrength=0.15 * unit.molar, neutralize=True)
system = ff.createSystem(modeller.topology, nonbondedMethod=app.PME, nonbondedCutoff=1.0 * unit.nanometer,
                         constraints=app.HBonds, hydrogenMass=None)
open("system.xml", "w").write(mm.XmlSerializer.serialize(system))
app.PDBFile.writeFile(modeller.topology, modeller.positions, open("prepared.pdb", "w"))
```

3. **Verify net charge, atom counts, box vectors, and nonbonded parameters** directly from the serialized `System` (confirm `sum(q_i) ≈ 0.0 e` for PME periodic runs and finite single-point energy before dynamics).

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical All-Atom Range | Pitfall / Warning |
| --- | --- | --- |
| Solvent box `padding` | `1.0–1.2 nm` (`10–12 Å`) minimum from solute | Too small (`< 0.8 nm`) causes periodic self-interaction |
| Periodic `nonbondedCutoff` | `0.9–1.2 nm` (`< 0.5 * min(box_X, box_Y, box_Z)`) | Cutoff exceeding half shortest box edge fails PME |
| Net system charge (PME) | `0.00 ± 1e-4 e` (`neutralize=True`) | Non-neutral PME boxes introduce uniform background charge artifacts |
| Ionic strength | `0.15 M` NaCl (physiological default) | Confirm counterion parameters match the selected water model |
| OpenMM length / energy units | **nm** and **kJ/mol** (`1 nm = 10 Å`, `1 kcal/mol = 4.184 kJ/mol`) | Passing Å numbers without `unit.angstrom` shrinks boxes 10x |
| Small-molecule / cofactor params | Explicit GAFF2/OpenFF (`openmmforcefields`) template | `removeHeterogens` silently deletes bound ligands/metals if unchecked |

## Stop / Reject Conditions

- **Reject** calling `fixer.removeHeterogens(keepWater=False)` on a holo complex without first extracting and parameterizing intended ligands, cofactors, structural waters, or metal centers.
- **Reject** periodic PME systems with nonzero net charge (`|Q| > 1e-3 e`) or `nonbondedCutoff >= 0.5 * min_box_length`.
- **Stop** before using `hydrogenMass=4*unit.amu` (HMR for `4 fs` timestep) without explicitly documenting the mass-repartitioned protocol and testing stability.

## Acceptance Output

Return input PDB/mmCIF digest, PDBFixer missing-residue/atom report, target `pH`, exact force-field/water XML list, atom/water/ion counts, verified net charge (`e`), box dimensions (`nm`), and serialized `system.xml` + `prepared.pdb` digests.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/openmm-system-preparation.md)
