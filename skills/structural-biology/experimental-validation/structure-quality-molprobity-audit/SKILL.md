---
name: structure-quality-molprobity-audit
description: "Audit atomic stereochemistry and geometry using MolProbity score, Clashscore, Ramachandran and rotamer outliers, C-beta deviations, and complementary USalign/DSSP/FreeSASA checks."
---

# Atomic Structure Quality Audit (MolProbity, DSSP, FreeSASA, USalign)

Evaluate experimental, predicted, or MD-sampled protein structures for physical stereochemistry (`Clashscore`, `Ramachandran`, `Rotamer`, `Cβ` deviations, `MolProbity score`) alongside fold/surface/secondary-structure metrics.

## Decision Procedure & Commands

1. **Add hydrogens before clash analysis:** MolProbity all-atom contact analysis (`Clashscore`) requires explicitly placed/optimized hydrogens (`Reduce` / `phenix.reduce` or `molprobity.molprobity`); running clash checks on heavy-atom-only coordinates misses severe H–H steric overlaps.
2. **Run MolProbity (CCTBX/Phenix) plus complementary structural QC (`DSSP`, `FreeSASA`, `USalign`):**

```bash
# MolProbity geometry + all-atom clash audit (CCTBX/Phenix CLI):
molprobity.molprobity structure.cif output.prefix=mp_audit
# Secondary structure (DSSP) and solvent-accessible surface area (FreeSASA):
mkdssp -i structure.cif -o structure.dssp
freesasa --format=rsa structure.pdb > structure.rsa
# Structural superposition vs reference experimental structure (USalign):
USalign model.cif ref.cif -outfmt 2   # reports TM-score (normalized by each chain), RMSD (Å), aligned length
```

3. **Distinguish global score from localized active-site defects:** Even a good global MolProbity score (`< 1.5`) can conceal a single cis-non-proline peptide, distorted catalytic side chain, or `> 0.25 Å` Cβ deviation right in the binding pocket—inspect per-residue outlier lists around functional sites.

## Sanity Ranges & Worked Checks

| Metric | High-Quality Target | Warning / Action Threshold |
| --- | --- | --- |
| **MolProbity score** | `< 1.5` (comparable to high-res crystal) | `> 2.5` indicates significant steric/torsion defects |
| **Clashscore** (clashes / 1000 atoms, overlap `>= 0.4 Å`) | `< 5` (excellent), `< 10` (acceptable) | `> 15–20` requires energy relaxation/rebuilding before MD or docking |
| **Ramachandran favored / outliers** | `> 98%` favored, `< 0.2%` outliers | `< 95%` favored or `> 1%` outliers signals backbone distortion |
| **Rotamer outliers** | `< 1.0–1.5%` | `> 3%` flags poor side-chain packing or unrelaxed models |
| **Cβ deviations (`>= 0.25 Å`)** | `0` (or `< 0.5%` of residues) | Any Cβ deviation `>= 0.25 Å` flags backbone/side-chain incompatibility |
| **USalign TM-score (`0–1`)** | `> 0.5` same fold; `> 0.8` close backbone | Always specify which chain length normalizes `TM-score` |

## Stop / Reject Conditions

- **Reject** high-confidence predicted models (`pLDDT > 90`) for docking/MD without checking `Clashscore` and chirality/cis-peptide outliers (neural models can produce subtle steric clashes or D-amino-acid inversions).
- **Reject** comparing `Clashscore` across structures when one had hydrogens added (`Reduce`) and another did not.
- **Stop** before treating good stereochemistry (`MolProbity < 1.0`) as proof of correct biological fold or binding pose (use `USalign`/experimental density/map-to-model checks separately).

## Acceptance Output

Return input structure digest, tool versions (`MolProbity`/`CCTBX`, `DSSP`, `FreeSASA`, `USalign`), full global summary (`MolProbity score`, `Clashscore`, `Ramachandran favored/outliers`, `Rotamer outliers`, `Cβ deviations`, `cis-peptides`), localized active-site outlier table, and explicit relaxation recommendations.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/structure-quality-molprobity-audit.md)
