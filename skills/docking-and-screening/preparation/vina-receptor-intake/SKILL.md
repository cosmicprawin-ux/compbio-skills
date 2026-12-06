---
name: vina-receptor-intake
description: "Review an archived receptor and reference ligand, with chain, alternate-location, water, ion and cofactor decisions recorded for Vina preparation."
---

# Review and Prepare an AutoDock Vina Receptor

Audit receptor chains, alternate locations, protonation, waters, metals, and cofactors before exporting a `.pdbqt` receptor and defining the Vina docking grid box.

## Decision Procedure & Commands

1. **Bind receptor and reference ligand separately:** Record source PDB/mmCIF digest, model/assembly, author/label chain IDs, alternate locations (`altLoc`), missing side-chain/loop atoms near the pocket, and the reference ligand coordinates (keep holo redocking separate from apo/cross-docking).
2. **Record explicit keep/remove decisions for non-polymer components:** Document every water, metal ion, and cofactor. Retain the original experimental coordination context in the provenance receipt even when stripping waters for standard docking; preserving a single metal coordinate does NOT validate metal coordination energetics in Vina.
3. **Prepare receptor `.pdbqt` with pinned Meeko (`>=0.8.0`) and define grid box explicitly:**

```bash
# Meeko >=0.8.0 receptor preparation (pin Meeko version, templates, and explicit pocket box):
mk_prepare_receptor.py -i receptor_H.pdb -o receptor_prep -p -v \
  --box_center 12.5 -4.2 18.0 --box_size 22.0 22.0 22.0
# AutoDock Vina docking with explicit box, exhaustiveness, and deterministic seed:
vina --receptor receptor_prep.pdbqt --ligand ligand.pdbqt \
  --center_x 12.5 --center_y -4.2 --center_z 18.0 \
  --size_x 22.0 --size_y 22.0 --size_z 22.0 \
  --exhaustiveness 16 --num_modes 9 --seed 42 --out docked.pdbqt
```

4. **Check Meeko 0.8.0+ migration caveats:** Meeko 0.8.0 introduced JSON receptor input, template, and charge-handling updates; pin templates/charge configuration and verify source-to-prepared atom maps before comparing against earlier exports.

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical Range / Contract | Pitfall / Warning |
| --- | --- | --- |
| Grid box (`size_x/y/z`) | Typically `18–30 Å` (covers pocket + `>= 4–6 Å` margin; Vina warns `> 30 Å`) | Oversized boxes dilute sampling; undersized boxes clip ligand |
| `--exhaustiveness` | `8` (quick), `16–32` (production/flexible ligands) | Low exhaustiveness misses global minimum |
| Hydrogens / protonation | Explicit polar H on receptor (`HIS` HID/HIE/HIP assigned intentionally) | Missing polar H breaks H-bond scoring in Vina |
| Holo redocking control | Heavy-atom symmetry-corrected RMSD `< 2.0 Å` to crystal pose | High redocking RMSD flags bad box, protonation, or missing cofactor |
| Vina score (`kcal/mol`) | Relative pose/virtual-screening score (commonly `-12` to `-5 kcal/mol`) | NOT an experimental `ΔG` or calibrated `Kd` |

## Stop / Reject Conditions

- **Reject** docking into a receptor with unresolved missing pocket side chains, colliding alternate locations (`altLoc A/B` merged), or unassigned histidine/catalytic protonation states.
- **Reject** claiming validated metal/covalent binding energetics from standard Vina scoring (requires dedicated metal-coordination or covalent docking protocols).
- **Stop** if redocking into the holo crystal structure fails to recover the native binding mode without diagnosing protonation, bridging waters, or box bounds first.

## Acceptance Output

Return source PDB/mmCIF digest, chain/altLoc/water/ion/cofactor disposition table, Meeko & Vina versions, receptor `.pdbqt` + box config (`center`, `size`), exhaustiveness/seed, and redocking control status.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/vina-receptor-intake.md)
