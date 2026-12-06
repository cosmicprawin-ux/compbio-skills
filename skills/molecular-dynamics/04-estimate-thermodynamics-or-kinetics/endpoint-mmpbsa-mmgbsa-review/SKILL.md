---
name: endpoint-mmpbsa-mmgbsa-review
description: "Review MM/PBSA and MM/GBSA endpoint binding estimates using explicit topology, trajectory, solvent, entropy and uncertainty decisions before interpreting scores or residue decompositions."
---

# Review Endpoint MM/PBSA and MM/GBSA Estimates

Audit or configure noncovalent complex/receptor/ligand MM/PBSA or MM/GBSA calculations with consistent topology lineage, explicit trajectory protocol, declared solvent Hamiltonian, separate entropy accounting, and correlation-aware uncertainty.

## Decision Procedure & Commands

1. **Partition the three chemical species exactly:** Record ligand protonation/tautomer, stereochemistry, net charge, cofactors, and the fate of structural waters/ions. Retained receptor + ligand atoms must partition the complex with zero overlap and zero omission; if a structural water or metal stays with the receptor, it must remain in the receptor topology/coordinates.
2. **Verify shared topology lineage:** Derive dry complex/receptor/ligand topologies from the exact solvated topology that generated the trajectory (`ante-MMPBSA.py`) so atom order, types, charges, and PB/GB radii (`PBRadii`) match identically. Reject independently recharged or reordered partners.
3. **Declare single-trajectory vs multiple-trajectory protocol:** Single-trajectory (1-traj) extracts complex, receptor, and ligand from identical frames (assuming bound-like unbound conformations; internal bonded/1-4 terms cancel). Multiple-trajectory (3-traj) captures reorganization energy but needs independent equilibration and error propagation. Note: Amber `MMPBSA.py` silently extracts a missing partner trajectory from the complex, creating an unintended mixed protocol.
4. **Pin the endpoint Hamiltonian and run/inspect:**

```bash
# Derive matched dry topologies from the producing solvated topology (AmberTools):
ante-MMPBSA.py -p solvated.prmtop -c complex.prmtop -r receptor.prmtop -l ligand.prmtop \
  -s ':WAT,Na+,Cl-' -n ':LIG' --radii=mbondi2
# Execute MMPBSA.py (specify igb/ipb, saltcon, radii, startframe/interval explicitly):
MMPBSA.py -O -i mmpbsa.in -o FINAL_RESULTS_MMPBSA.dat -eo per_frame.csv \
  -sp solvated.prmtop -cp complex.prmtop -rp receptor.prmtop -lp ligand.prmtop -y prod.nc
```

5. **Keep enthalpy/solvation separate from entropy:** Explicitly report whether `-TΔS` (normal-mode, quasiharmonic, or interaction entropy) was omitted or computed (recording method, temperature, frame subset, and convergence). Never graft an entropy estimate from a different protonation/water state.
6. **Audit per-frame traces and correlation-aware uncertainty:** Verify bonded/1-4 cancellation (`ΔBOND == ΔANGLE == ΔDIHED == 0` in 1-traj), check for nonfinite/outlier frames, and estimate SE across independent replicas or decorrelated blocks (raw frame count `N_frames` severely underestimates uncertainty).
7. **Qualify residue decomposition (`idecomp`):** Treat per-residue decomposition as a model- and grouping-dependent energy partition—not a residue binding free energy or mutation `ΔΔG` prediction.

## Sanity Ranges & Worked Checks

| Diagnostic / Setting | Expected / Typical Contract | Red Flag |
| --- | --- | --- |
| 1-traj bonded cancellation | `ΔBOND`, `ΔANGLE`, `ΔDIHED`, `Δ1-4` = `0.00 kcal/mol` | Nonzero value proves topology/atom-order mismatch |
| Radii vs GB model | `igb=2` or `5` -> `mbondi2`; `igb=8` -> `mbondi3` | Mismatched `PBRadii` invalidates polar solvation |
| Internal dielectric (`indi`) | `1.0` standard; `2.0–4.0` for highly polar/charged pockets (must be fixed across series) | Tuning `indi` per ligand breaks comparability |
| Uncertainty unit | Independent replicas or block-averaged SE (`g` autocorrelation) | Reporting `SD / sqrt(N_frames)` on correlated snapshots |
| Scope of `ΔG_bind` | Relative ranking score (kcal/mol); omits/approximates `-TΔS` | Equating raw MM/GBSA enthalpy with experimental `Kd` or ABFE/RBFE |

## Stop / Reject Conditions

- **Reject** if receptor + ligand atoms do not partition the complex exactly or if 1-traj bonded terms fail to cancel.
- **Reject** comparing ligands computed with different GB/PB models, `indi`, `saltcon`, radii, or mixed 1-traj/3-traj protocols.
- **Stop** before using MM/PBSA for covalent adducts or unparameterized metal centers without a justified model.

## Acceptance Output

Return species/topology digests, protocol (`1-traj` vs `3-traj`), frame selection, solvent settings (`igb`/`ipb`, `indi`, `exdi`, `saltcon`, `PBRadii`), per-component arithmetic (`kcal/mol`), entropy status, replica/block SE, and limitations. See [solvent and trajectory decisions](../../../../references/guide-e802292f39fb0825.md), [continuum review](../continuum-electrostatics-energy-review/SKILL.md), and [endpoint execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/scientific-workflows/molecular-dynamics/endpoint-binding-energy-execution/SKILL.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/endpoint-mmpbsa-mmgbsa-review.md)
