---
name: continuum-electrostatics-energy-review
description: "Use to review PB/GB partner energies and grid provenance without conflating energy differences with binding free energy."
---

# Review Continuum-Electrostatics Energy Bookkeeping

Audit Poisson–Boltzmann (PB) and Generalized Born (GB) electrostatic binding/solvation energies (`DelPhi`, `APBS`, `PBSA`, `MMPBSA.py`) with matched grids, dielectrics, radii, and exact complex-minus-partners arithmetic.

## Decision Procedure & Commands

1. **Freeze charge/radius parameters and solver grid across complex and both partners:** Record exact force field / PQR source (`AMBER`/`CHARMM`/`PARSE`), protonation states, internal/external dielectrics (`ε_in`, `ε_out`), ionic strength (`I`, `M`), surface definition (molecular/Gaussian/spline), boundary conditions, and focusing grid spacing (`scale` in grids/`Å` or `dime`/`cglen`/`fglen`).
2. **Compute complex-minus-partner energy on an IDENTICAL grid (cancels artificial self-energy):** In finite-difference PB (`APBS`/`DelPhi`), grid-artifact self-energies cancel ONLY when complex, receptor, and ligand are evaluated on the **exact same 3D grid origin and spacing**!

```python
# Exact continuum electrostatic binding accounting (verify units: kT -> kcal/mol at 298.15 K = 0.59248):
kBT_kcal = 1.987204e-3 * 298.15  # 0.59248 kcal/mol (or 2.47896 kJ/mol)
# For APBS/DelPhi outputs in kT on IDENTICAL grid (same origin, dime, spacing):
dE_elec_kT = E_complex_kT - (E_receptor_kT + E_ligand_kT)
dE_elec_kcal = dE_elec_kT * kBT_kcal
# Total polar binding = Coulombic (in epsilon_in) + polar desolvation (PB/GB):
dG_polar_kcal = dE_coul_kcal + dG_pb_solv_kcal
print(f"dE_elec={dE_elec_kT:.2f} kT ({dE_elec_kcal:.2f} kcal/mol), dG_polar={dG_polar_kcal:.2f} kcal/mol")
```

3. **Keep continuum arithmetic distinct from experimental binding free energy:** Arithmetic consistency (`ΔE = E_com - E_rec - E_lig`) verifies bookkeeping only—it omits conformational reorganization, explicit water bridges, nonpolar cavitation calibration, and binding entropy (`-TΔS`). Never convert solver-native columns (`kT`, `kJ/mol`, `kcal/mol`) without confirming the producer log's unit declaration.

## Sanity Ranges & Worked Checks

| Parameter / Diagnostic | Typical PB / GB Contract | Pitfall / Failure Signal |
| --- | --- | --- |
| Grid alignment (`APBS`/`DelPhi`) | Identical grid center, dimensions, and spacing for complex, receptor, ligand | Separate auto-centered grids introduce `10–50+ kcal/mol` self-energy error |
| Grid resolution | `<= 0.5 Å` (`>= 2.0 grids/Å`), `perfil <= 70–80%` (`DelPhi`) | Coarse grid (`> 1.0 Å`) fails to converge desolvation energy |
| Dielectric pair (`ε_in` / `ε_out`) | `ε_in = 1–4` (rigid MM/PBSA) or `4–8` (Gaussian/polarizable); `ε_out ≈ 80` | Comparing `ε_in = 1` vs `ε_in = 4` changes `ΔG_elec` by up to `4x` |
| Unit conversion (`298.15 K`) | `1 kT = 0.59248 kcal/mol = 2.47896 kJ/mol` | Confusing `kT`, `kJ/mol`, and `kcal/mol` breaks all comparisons |
| Sign of polar desolvation | Usually **unfavorable (`> 0`)** upon burying charged groups, offsetting favorable Coulombic attraction | Net `ΔG_polar` near `0` or slightly positive is physically common for polar interfaces |

## Stop / Reject Conditions

- **Reject** subtracting `E_complex - E_receptor - E_ligand` when the three PB calculations used different grid origins, grid spacings, `ε_in`, ionic strength, or radii sets.
- **Reject** converting raw energy columns to `kcal/mol` when the producing solver log did not declare whether output units are `kT`, `kJ/mol`, or `kcal/mol`.
- **Stop** before reporting continuum electrostatic `ΔG_polar` as total experimental binding free energy `ΔG_bind`.

## Acceptance Output

Return solver/version (`DelPhi`/`APBS`/`PBSA`), charge/radii source, identical-grid verification, `(ε_in, ε_out, I, spacing)`, native and converted component table (`ΔE_coul`, `ΔG_pb`, `ΔG_np`, `ΔG_polar`), and explicit entropy/ensemble omissions.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/continuum-electrostatics-energy-review.md)
