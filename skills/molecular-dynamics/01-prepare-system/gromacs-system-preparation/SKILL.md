---
name: gromacs-system-preparation
description: "Prepare and audit a protein coordinate and topology pair using GROMACS force-field templates, periodic solvent, ions, and resolved includes."
---

# Prepare a GROMACS Molecular System

Build and audit a GROMACS coordinate and topology pair (`pdb2gmx -> editconf -> solvate -> genion -> grompp`) with explicit force-field/water pairing, ion-accounting accuracy, and resolved `.itp` include trees.

## Decision Procedure & Commands

1. **Inventory every component before calling `pdb2gmx`:** Confirm chains, termini, disulfide bonds, histidine/titratable states, missing atoms, cofactors, and ligands. Never let `pdb2gmx` silently strip `HETATM` ligands/metals—extract and parameterize retained ligands separately (`#include "ligand.itp"`).
2. **Run GROMACS preparation with pinned force field, water model, box clearance, and verified ion concentration:**

```bash
# 1. Protein topology & coordinates (review termini, protonation, and GROMACS 2026 -rtpres CMAP renaming):
gmx pdb2gmx -f protein_clean.pdb -o processed.gro -p topol.top -ff amber14sb -water tip3p
# 2. Periodic box (>= 1.0-1.2 nm solute-to-edge clearance; dodecahedron saves ~29% solvent vs cubic):
gmx editconf -f processed.gro -o boxed.gro -c -d 1.2 -bt dodecahedron
# 3. Solvate and generate ions TPR (check include tree cleanly):
gmx solvate -cp boxed.gro -cs spc216.gro -o solvated.gro -p topol.top
gmx grompp -f ions.mdp -c solvated.gro -p topol.top -o ions.tpr -maxwarn 1
# 4. Replace SOL only (NOTE: in GROMACS 2025+, -conc uses TPR volume and ignores pre-existing ions; -neutral adds on top!):
echo "SOL" | gmx genion -s ions.tpr -o ionized.gro -p topol.top -pname NA -nname CL -conc 0.15 -neutral
# 5. Build minimization TPR and inspect warnings & total charge:
gmx grompp -f em.mdp -c ionized.gro -p topol.top -o em.tpr -po mdout_em.mdp
```

3. **Check GROMACS 2026 force-field port caveats (through 2026-11-29):** [GROMACS 2026](https://manual.gromacs.org/documentation/2026.4/release-notes/2026/major/features.html) adds `ff14SB`/`ff19SB` ports (validation-pending; pair `AMBER19SB` with `OPC`/`OPC3` and verify CMAP terms) and defaults `pdb2gmx -rtpres` to `auto` (can rename residues for CMAP—retain the source-to-prepared residue map!).

## Sanity Ranges & Worked Checks

| Parameter / Step | Expected Standard | Critical Pitfall |
| --- | --- | --- |
| Box clearance (`-d`) | `>= 1.0–1.2 nm` (`>= 2.0–2.4 nm` between periodic images, `> 2 * rcut`) | `-d 0.5 nm` allows direct solute self-interaction across PBC |
| Net system charge (`grompp`) | `0.000 ± 1e-4 e` after `genion -neutral` | Nonzero net charge triggers PME background charge warning |
| `genion -conc` + `-neutral` | Report **actual final** ion counts in `[ molecules ]` | `-conc` computes added salt from total box volume and ignores retained crystallographic ions |
| Force field + water match | `ff14SB + TIP3P`; `ff19SB + OPC`; `CHARMM36m + CHARMM TIP3P` | Mixing incompatible water/ion parameters corrupts solvation and electrostatics |
| `grompp -maxwarn` | Resolve root cause of every warning (`0` warnings for production!) | Blind `-maxwarn 99` hides missing parameters, wrong charge, or broken box |

## Stop / Reject Conditions

- **Reject** calling a complex "prepared" when `HETATM` ligands, cofactors, or coordinated metals were silently discarded by `pdb2gmx`.
- **Reject** running `grompp` with unresolved charge warnings, mismatched `[ molecules ]` counts vs `.gro` atoms, or unverified `-maxwarn` overrides.
- **Stop** if `pdb2gmx -rtpres auto` silently renames residues without recording a reversible source-to-prepared residue/atom map.

## Acceptance Output

Return exact `gmx --version`, force-field/water/ion versions, box geometry & dimensions (`nm`), final `[ molecules ]` inventory, verified net charge (`e`), `grompp` warning audit, and digests of `ionized.gro`, `topol.top`, and `em.tpr`.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-system-preparation.md)
