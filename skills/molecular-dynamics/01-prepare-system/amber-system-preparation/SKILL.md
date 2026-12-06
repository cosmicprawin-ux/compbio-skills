---
name: amber-system-preparation
description: "Build and verify an Amber topology and periodic coordinate pair with LEaP for a small explicit-solvent protein preparation check."
---

# Prepare an Amber System with LEaP

Build and audit an Amber periodic topology (`.prmtop`) and coordinate (`.inpcrd`/`.rst7`) pair with `tleap`, matched force-field/water models, `check UNIT` verification, and independent ParmEd readback.

## Decision Procedure & Commands

1. **Inventory solute components & pair matched Amber force-field/water models:** Official Amber guidance pairs **`ff19SB` + `OPC`** (recommended modern default) or **`ff14SB` + `TIP3P`** (legacy/historical replication)—never mix incompatible water/ion parameter files. Assign explicit histidine (`HID`/`HIE`/`HIP`), disulfide (`CYX` + `bond` commands), terminal caps (`ACE`/`NME`), and separate GAFF2/MCPB parameters for retained ligands/metals.
2. **Run deterministic `tleap` script with `check` and verify `prmtop`/`inpcrd` readback via ParmEd:**

```bash
# tleap.in — explicit ff19SB + OPC + 150 mM NaCl setup (record exact AmberTools version):
cat << 'EOF' > tleap.in
source leaprc.protein.ff19SB
source leaprc.water.opc
mol = loadpdb protein_clean.pdb
solvateOct mol OPCBOX 12.0
addIonsRand mol Na+ 0
addIonsRand mol Cl- 0
check mol
saveamberparm mol system.prmtop system.inpcrd
savepdb mol system_leap.pdb
quit
EOF
tleap -f tleap.in > tleap.log 2>&1
```

```python
import parmed as pmd, numpy as np
s = pmd.load_file("system.prmtop", "system.inpcrd")
net_q = sum(a.charge for a in s.atoms)
print(f"atoms={len(s.atoms)}, net_charge={net_q:.5f} e, box={s.box}, finite={np.all(np.isfinite(s.coordinates))}")
assert abs(net_q) < 1e-3 and s.box is not None and np.all(np.isfinite(s.coordinates))
```

3. **Check AmberTools version caveats (through 2026-11-29):** Record exact AmberTools release ([AmberTools 26](https://ambermd.org/AmberTools.php) introduced GAFF2/preparation updates); keep `tleap.in`, `tleap.log`, and `PBRadii` (`set default PBRadii mbondi2` or `mbondi3` if running GB/MM-GBSA!) alongside `.prmtop`.

## Sanity Ranges & Worked Checks

| Parameter / Check | Expected Standard | Pitfall / Warning |
| --- | --- | --- |
| Force field + water | `ff19SB + OPC` (modern) or `ff14SB + TIP3P` (legacy) | Pairing `ff19SB` with `TIP3P` degrades backbone CMAP accuracy |
| Solvent buffer (`solvateOct`/`Box`) | `>= 10.0–12.0 Å` (`solvateOct` reduces water count ~25–30%) | Buffer `< 8 Å` risks periodic image self-interaction |
| `tleap` `check mol` | `0` fatal missing parameters (`Errors: 0`); inspect close-contact warnings | Proceeding after `FATAL: Atom ... does not have a type` breaks topology |
| Net charge (PME) | `|net_q| < 1e-3 e` (`addIonsRand` avoids localized ion clustering) | Legacy `addIons` places counterions at grid extrema and can trap ions |
| `PBRadii` setting | `mbondi2` (`igb=2,5`) or `mbondi3` (`igb=8`) if GB/MMPBSA planned | Default `mbondi` mismatches `igb=2/5/8` |

## Stop / Reject Conditions

- **Reject** a `tleap` build with `FATAL` missing atom-type/parameter errors, unbonded disulfide `CYX` pairs, or silently dropped `HETATM` ligands/metals.
- **Reject** running Amber `tleap`/`MMPBSA.py` inside a polluted external Python environment—clear `PYTHONPATH`, `PYTHONHOME`, `VIRTUAL_ENV`, and set `PYTHONNOUSERSITE=1` before loading the Amber module!
- **Stop** before claiming that a dry intermediate or capped-peptide smoke test qualifies a complete holo/metalloprotein complex.

## Acceptance Output

Return AmberTools version, `tleap.in` and `tleap.log` error/warning summary, force-field/water/`PBRadii` settings, ParmEd readback `(n_atoms, net_charge, box, finiteness)`, and `system.prmtop`/`system.inpcrd` digests.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-system-preparation.md)
