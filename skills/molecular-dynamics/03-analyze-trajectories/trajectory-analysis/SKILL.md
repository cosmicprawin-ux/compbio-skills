---
name: trajectory-analysis
description: "Check a molecular trajectory against its producing topology, validate periodic imaging, and measure fitted RMSD. Use for PSF/DCD pairing, archived NAMD trajectories and periodic-cell checks."
---

# Trajectory Identity, Periodic Imaging, and RMSD Analysis

Verify topology–trajectory correspondence, inspect periodic unit cells and molecule wrapping, and compute clearly scoped fitted RMSD without distorting exported coordinates.

## Decision Procedure & Commands

1. **Verify topology, atom count, and timebase before loading:** Inspect headers and working-memory footprint first. Atom-count equality alone is insufficient—cross-check residue/atom order against a producing reference structure, and obtain frame times from the producing log or validated trajectory metadata.
2. **Repair PBC wrapping before imaging and analysis:** Check per-frame unit-cell dimensions and bonded lengths to detect molecules split across periodic boundaries. Unwrap/make whole first, center the target solute, then re-image solvent/ions into the primary cell.
3. **Run bounded imaging & separate RMSD measurement (MDAnalysis / CPPTRAJ / GROMACS):**

```python
import MDAnalysis as mda
from MDAnalysis import transformations as trans
from MDAnalysis.analysis import rms

u = mda.Universe("system.psf", "prod.dcd")  # or .tpr/.xtc, .prmtop/.nc
print(f"atoms={len(u.atoms)}, frames={len(u.trajectory)}, dt_ps={u.trajectory.dt}")
solute = u.select_atoms("protein")
# Unwrap split chains -> center solute -> wrap solvent (keep RMSD separate from exported coordinates):
u.trajectory.add_transformations(trans.unwrap(u.atoms), trans.center_in_box(solute), trans.wrap(u.atoms))
R = rms.RMSD(u, select="protein and name CA", groupselections=["resname LIG and not name H*"]).run()
# Columns: [frame, time_ps, backbone_fit_CA_rmsd_A, ligand_rmsd_after_CA_fit_A]
```

4. **Check reader/backend version caveats (through 2026-11-29):** Record exact backend (`CPPTRAJ`, `MDAnalysis`, `gmx trjconv`). For [MDAnalysis 2.11.0](https://github.com/MDAnalysis/mdanalysis/releases/tag/package-2.11.0), verify TPR position/velocity unit handling, triclinic cutoff searches, and serial/parallel agreement; for CPPTRAJ DCD reads, verify orthorhombic vs triclinic cell conventions explicitly.

## Sanity Ranges & Worked Checks

| Check | Expected Value / Contract | Failure Signal |
| --- | --- | --- |
| Atom count & order | Exact match (`len(top) == n_atoms_traj`), verified residue names/IDs | Scrambled bonds or `>5 Å` covalent bond lengths |
| PBC cell vectors (`dimensions`) | Positive `a, b, c > 0` and valid angles (`90°` orthorhombic, valid triclinic) | All-zero box disables PBC imaging silently |
| Whole-molecule check | Max C–C / C–N covalent bond `< 2.0 Å` across all frames | `> 10 Å` spikes prove split molecules across PBC |
| Self-reference RMSD (`t=0`) | `0.00 Å` (`0.00 nm`) for identical reference frame | Nonzero self-RMSD indicates selection or atom-order mismatch |
| RMSD unit consistency | MDAnalysis/CPPTRAJ = **Å**; `gmx rms` = **nm** (`1 nm = 10 Å`) | Mixing Å and nm causes 10x interpretation errors |

## Stop / Reject Conditions

- **Reject** RMSD or contact curves computed on an un-imaged multimeric complex or ligand jumping across periodic boundaries (manifests as sudden `20–60 Å` step spikes).
- **Reject** overwriting the imaged trajectory with a superposed coordinate set when downstream analysis needs the periodic box (keep fitting separate from imaged exports).
- **Stop** before extrapolating short-window RMSD plateaus into proof of global conformational convergence.

## Acceptance Output

Return topology/trajectory digests, backend/version, frame count and `dt`, unit-cell audit, PBC imaging order, explicit fit vs measure vs reference atom selections, RMSD units (`Å` or `nm`), and max-bond sanity verification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-analysis.md)
