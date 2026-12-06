---
name: gnina-ml-docking-vs-physics-audit
description: "Run and audit GNINA CNN-scored docking against AutoDock Vina physics scores while checking CNNscore, CNNaffinity, internal ligand strain and pose validity."
---

# GNINA ML Docking vs Physics-Based Scoring Audit

Execute and compare **GNINA** (CNN-based docking/rescoring) against **AutoDock Vina** physics scoring while keeping `CNNscore` (pose probability), `CNNaffinity` (predicted `pK`), and `Vina` affinity (`kcal/mol`) distinct and checking ligand strain/clashes.

## Decision Procedure & Commands

1. **Choose the explicit `--cnn_scoring` mode and record receptor/ligand prep:** GNINA supports `none` (pure Vina), `rescore` (Vina search + CNN reranking—fast, default), `refinement` (Vina search + CNN gradient refinement), and `all` (CNN during search—slowest, highest GPU cost). Never mix scoring modes across a compound series.
2. **Run GNINA with deterministic seed and inspect all three score columns together:**

```bash
# GNINA docking with explicit pocket autobox (or explicit center/size) and rescoring:
gnina -r receptor_H.pdb -l ligand_3d_H.sdf \
  --autobox_ligand ref_ligand.sdf --autobox_add 4 \
  --cnn_scoring rescore --exhaustiveness 16 --num_modes 9 --seed 42 \
  -o gnina_poses.sdf.gz --log gnina.log
# Inspect Vina minimizedAffinity (kcal/mol), CNNscore (0-1 pose prob), and CNNaffinity (pK units):
grep -E "^[[:space:]]*[1-9][[:space:]]" gnina.log
```

3. **Audit physics vs ML disagreement and pose strain (`PoseBusters` / RDKit):** CNN scorers can assign high `CNNscore` (`> 0.8`) to poses with unphysical internal bond/torsion strain, flipped stereochemistry, or severe receptor steric clashes that Vina penalizes heavily (`Vina > 0 kcal/mol`). Always check symmetry-corrected redocking RMSD (`spyrmsd`), intra-ligand strain, and steric clashes alongside CNN scores.

## Sanity Ranges & Worked Checks

| Output Column | Physical Meaning & Units | Healthy Range / Warning |
| --- | --- | --- |
| `CNNscore` (`0–1`) | Calibrated probability that pose is `< 2 Å` RMSD to native | `> 0.7–0.8` promising pose; NOT a binding affinity (`pK` or `ΔG`) |
| `CNNaffinity` (`pK`) | Predicted `-log10(Kd or Ki in M)` (e.g., `7.0` ≈ `100 nM`, `9.0` ≈ `1 nM`) | Larger = tighter; verify against assay domain (not calibrated on novel targets) |
| `Vina` / `minimizedAffinity` (`kcal/mol`) | Physics/empirical score (`-12` to `-5 kcal/mol` typical) | Positive (`> 0`) or weak (`> -4`) with high `CNNscore` flags steric clash! |
| `CNN_VS` (`CNNscore × CNNaffinity`) | Composite virtual-screening ranking score | Use for hit-list enrichment, NOT for thermodynamic `ΔG` claims |
| Pose validity | Zero severe clashes, preserved chirality, reasonable internal strain | ML refinement (`--cnn_scoring refinement`) can distort bond lengths/angles if unchecked |

## Stop / Reject Conditions

- **Reject** ranking poses solely by `CNNscore` or `CNNaffinity` when `Vina` physics score indicates severe steric clashes (`> 0 kcal/mol`) or RDKit/PoseBusters flags invalid valence, flipped stereochemistry, or strained rings.
- **Reject** claiming superior affinity accuracy over Vina on a benchmark whose test complexes share `>30%` sequence identity or identical ligands with GNINA's PDBbind/CrossDocked training set (memorization/data leakage!).
- **Stop** before extrapolating `CNNaffinity` (`pK`) into experimental `ΔG` for covalent inhibitors, metalloproteins, or macrocycles outside training coverage.

## Acceptance Output

Return GNINA version, `--cnn_scoring` mode, CNN ensemble name, box/autobox config, exhaustiveness/seed, per-pose table `(mode, Vina_kcal, CNNscore, CNNaffinity_pK, CNN_VS, clash_or_strain_check)`, and redocking/leakage caveats.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gnina-ml-docking-vs-physics-audit.md)
