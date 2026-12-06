---
name: membrane-protein-bilayer-construction
description: "Construct a justified membrane/parameter handoff while preserving packing and penetration controls."
---

# Membrane Protein Bilayer Construction and Packing Audit

Assemble and audit a protein–bilayer–solvent–ion system (atomistic CHARMM36m/Amber Lipid21 or coarse-grained Martini 3) with verified leaflet composition, ring-penetration checks, ion neutrality, and semi-isotropic relaxation handoff.

## Decision Procedure & Commands

1. **Pin compatible protein + lipid + water + ion force fields together:** Never mix incompatible families (e.g., Martini 2 vs Martini 3, or CHARMM36m protein with mismatched water/ion parameters). Start from a transmembrane-oriented protein (OPM/PPM tilt & hydrophobic thickness) and declare biological leaflet composition (e.g., POPC/POPE/cholesterol asymmetry) explicitly.
2. **Audit topology molecule order, leaflet area-per-lipid, and topological ring penetration before minimization:** Distance-only clash checks miss **ring/acyl-chain piercings** (a lipid tail threading through an aromatic ring or sterol)!

```python
import MDAnalysis as mda, numpy as np

u = mda.Universe("step5_input.psf", "step5_input.pdb")  # or topol.tpr / system.gro
box = u.dimensions[:3]  # [Lx, Ly, Lz] in Å
upper = u.select_atoms("name P and prop z > " + str(box[2] / 2.0))
lower = u.select_atoms("name P and prop z <= " + str(box[2] / 2.0))
prot_xy = u.select_atoms("protein")
print(f"Box (Å): {box.round(1)} | Upper P={len(upper)}, Lower P={len(lower)} | Total atoms={len(u.atoms)}")
# Verify zero net charge from topology (e.g., parmed/gmx grompp) & check minimum heavy-atom overlap!
```

3. **Verify coordinate-to-topology agreement and semi-isotropic relaxation setup:** Reopen the generated `.top`/`.gro` or `.prmtop`/`.inpcrd` independently to confirm molecule order in `[ molecules ]`, total net charge (`0.00 e` for PME), full triclinic/orthorhombic box matrix, and staged restraint release (`semiisotropic` `C-rescale` barostat in GROMACS; `ntp=2` + `csurften` in Amber).

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical Bilayer Range | Critical Failure / Pitfall |
| --- | --- | --- |
| Area per lipid (APL, POPC at `303–310 K`) | `~62–68 Å²` (lower `~45–55 Å²` with 20–30% cholesterol) | Unmatched upper/lower leaflet APL creates artificial bilayer curvature/buckling |
| Water thickness above/below headgroups | `>= 15–22 Å` per side (`>= 30–45 Å` total water slab) | Thin water layer causes periodic protein self-interaction across Z |
| Lipid-tail / aromatic-ring piercing | **Zero** topological piercings (`CHARMM-GUI` / `ring_piercing` check) | Pierced rings explode immediately or trap unphysical conformations in MD |
| Barostat coupling (NPT) | **Semi-isotropic** (`XY` coupled, `Z` independent; `compressibility = 4.5e-5 bar^-1`) | Isotropic coupling distorts membrane thickness & APL! |
| Net charge & ionic strength | `0.00 e` net charge (`0.15 M` KCl or NaCl) | Check `[ molecules ]` ion counts match `.gro` coordinates exactly |

## Stop / Reject Conditions

- **Reject** proceeding to MD when upper/lower leaflet areas are grossly mismatched, acyl chains pierce aromatic/cholesterol rings, or water/ion molecules remain trapped inside the hydrophobic bilayer core.
- **Reject** using isotropic pressure coupling on a planar lipid bilayer or silently dropping nonstandard ligands/cofactors to make a builder succeed.
- **Stop** before treating successful bilayer construction or short restrained minimization as proof of equilibrated lipid packing or physiological membrane insertion.

## Acceptance Output

Return orientation provenance, force-field/lipid/water/ion versions, upper/lower leaflet counts & APL, water-slab thickness (`Å`), net charge, ring-piercing/core-water check, and staged semi-isotropic relaxation handoff. See [native procedure](../../../../references/guide-d0beaa15936be7d9.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/membrane-protein-bilayer-construction.md)
