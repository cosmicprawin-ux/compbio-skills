---
name: continuum-pka-propka-delphi-review
description: "Compare and audit empirical PROPKA versus continuum Poisson-Boltzmann DelPhi/APBS protein pKa calculations with explicit internal dielectric, ionic strength, coupled sites and pH 7.4 checks."
---

# Continuum and Empirical Protein pKa Review (PROPKA / DelPhi / APBS)

Choose, execute, and compare empirical (`PROPKA`) versus Poisson–Boltzmann continuum electrostatics (`DelPhi`/`DelPhiPKa`/`APBS`) `pKa` predictions with explicit internal dielectric, ionic strength, and coupled-site controls.

## Decision Procedure & Commands

1. **Choose the physics level to match the question:**
   - **Empirical (`PROPKA3`):** Fast (`<1 s`), calibrated on empirical desolvation/H-bond/charge rules; ideal for rapid triage at `pH 7.4`, but omits explicit solvent grids, ionic-strength dependence, and exact non-standard ligand/membrane dielectrics.
   - **Continuum Poisson–Boltzmann (`DelPhiPKa` / `DelPhi` / `APBS` + `PDB2PQR`):** Solves linearized/nonlinear PBE on a 3D grid with explicit internal dielectric (`ε_in`), solvent dielectric (`ε_out ≈ 80`), salt concentration (`I`, `M`), and Gaussian or molecular-surface smooth dielectric boundaries—essential for buried charges, active-site coupling, salt effects, and mutation electrostatics.
2. **Run PROPKA3 and/or prepare PQR + PB grid inputs with pinned parameters:**

```bash
# Empirical PROPKA3 triage:
propka3 --quiet receptor_clean.pdb   # writes receptor_clean.pka
# PDB2PQR preparation for APBS/DelPhi continuum electrostatics (record force field & radii):
pdb2pqr --ff=AMBER --with-ph=7.4 --titration-state-method=propka \
  --keep-chain receptor_clean.pdb receptor_ph74.pqr
# Inspect strongly shifted or pH-7.4 borderline titratable residues (|pKa - 7.4| <= 1.0):
awk '/^(ASP|GLU|HIS|CYS|TYR|LYS|ARG)/ && ($4 >= 6.4 && $4 <= 8.4) {print $1,$2,$3,$4}' receptor_clean.pka
```

3. **Audit sensitivity to `ε_in`, grid spacing, and coupled sites:** For continuum PB `pKa` calculations, test sensitivity across `ε_in` (typically `4–8` for rigid/Gaussian smooth-dielectric models like DelPhiPKa; `10–20` for single-conformation rigid PBE approximations capturing implicit dipolar relaxation), verify grid convergence (`scale >= 2.0 grids/Å` or fine focusing), and check pairwise electrostatic interaction energies (`> 1–2 kcal/mol`) among clustered titratable residues.

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical Continuum / Empirical Range | Pitfall / Caution |
| --- | --- | --- |
| Protein dielectric `ε_in` | `4–8` (Gaussian/flexible PB, e.g., DelPhiPKa); `10–20` (single-conformer rigid PB) | `ε_in = 1–2` on a rigid crystal structure severely overestimates buried `ΔpKa` shifts |
| Solvent dielectric `ε_out` & salt | `ε_out = 78.5–80.0` (water at `298–300 K`), `I = 0.15 M` | Omitting salt exaggerates long-range surface charge coupling |
| Grid resolution (`DelPhi`/`APBS`) | `<= 0.5 Å` (`>= 2.0 grids/Å`) with `perfil <= 70–80%` | Coarse grids (`> 1.0 Å`) cause large self-energy/desolvation discretization error |
| Borderline `pH 7.4` window | `6.4 <= pKa <= 8.4` (`|pKa - pH| <= 1.0`) | Single-state assignment is fragile; retain alternative protonation states |
| Histidine tautomers | `pKa` gives `HIP` vs neutral; H-bond network chooses `HID` vs `HIE` | Neither PROPKA nor scalar `pKa` alone resolves `HID`/`HIE` without H-network |

## Stop / Reject Conditions

- **Reject** comparing continuum PB `pKa` shifts computed at different `ε_in`, radii sets (`PARSE` vs `AMBER`/`CHARMM`), or surface definitions (Gaussian vs molecular/van der Waals) without noting the protocol change.
- **Reject** treating a single-structure `pKa` prediction of a deeply buried ionizable residue (`|ΔpKa| > 3–4` units) as quantitative without testing conformational relaxation or multi-conformer ensembles.
- **Stop** when ligands, cofactors, or metal ions (`Zn²⁺`, `Mg²⁺`, heme) are within `8 Å` of a titratable site and were omitted from the calculation.

## Acceptance Output

Return method and version (`PROPKA3`/`DelPhiPKa`/`APBS`/`PDB2PQR`), charge/radii force field, `ε_in`/`ε_out`/ionic strength/grid scale, table of shifted and borderline (`|pKa - pH| <= 1.0`) residues with coupled partners, and explicit conformational/ligand limits.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/continuum-pka-propka-delphi-review.md)
