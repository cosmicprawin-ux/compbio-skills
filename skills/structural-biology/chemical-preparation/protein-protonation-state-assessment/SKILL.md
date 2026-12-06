---
name: protein-protonation-state-assessment
description: "Use when assigning or reviewing protein protonation, histidine tautomers, termini and ligand-coupled state hypotheses before docking or simulation."
---

# Protein Protonation State and pKa Assessment

Assign and audit titratable residue ionization states, histidine tautomers (`HID`/`HIE`/`HIP`), terminal capping, and ligand/metal-coupled shifts prior to docking, electrostatics, or MD.

## Decision Procedure & Commands

1. **Record construct and solution context:** Capture biological assembly, target simulation/assay `pH` (crystal crystallization `pH` is NOT automatically assay `pH`), missing loops/termini, ligands, cofactors, and metal centers. Preserve PDB chain IDs and insertion codes.
2. **Separate predicted `pKa` from microstate and tautomer assignment:** Compare target `pH` against predicted `pKa` with uncertainty (`±1.0 pH` unit). Histidine net charge (`HIP` `+1` vs neutral `0`) and neutral tautomer (`HID`/`HSD` Nδ1-H vs `HIE`/`HSE` Nε2-H) are **separate** decisions—a `pKa` value alone does not select `HID` vs `HIE`.
3. **Run versioned `pKa` / hydrogen-network assignment (PROPKA / PDB2PQR / DelPhiPKa) with full context:**

```bash
# PDB2PQR + PROPKA3 at explicit target pH (retains hydrogen-bond network optimization):
pdb2pqr --ff=AMBER --with-ph=7.4 --titration-state-method=propka \
  --keep-chain --drop-water input_clean.pdb output_ph74.pqr
# Inspect shifted residues and ambiguous pKa values near target pH (e.g., |pKa - pH| <= 1.0):
grep -E "^(ASP|GLU|HIS|LYS|ARG|CYS|TYR)" output_ph74.pqr.propka | head -n 30
```

4. **Handle unresolved termini and ligands/metals explicitly:** For missing N/C-terminal tails, decide between capping (`ACE`/`NME`) vs leaving charged termini (`NH3+`/`COO-`)—do not create artificial charges at chain breaks. Protein-only `pKa` runs ignore bound ligands/metals and can miss strong active-site shifts; evaluate coupled states explicitly. Note: PDB2PQR `.pqr` charges/radii are for continuum electrostatics (APBS/DelPhi), not a complete MD bonded topology.

## Sanity Ranges & Worked Checks

| Residue | Model Solution `pKa` | Typical State at `pH 7.4` | Flag for Manual Review |
| --- | ---: | --- | --- |
| `ASP` / `GLU` | `3.8` / `4.5` | Deprotonated (`-1`) | Shifted `pKa >= 6.4` (buried/active-site carboxyls -> `ASH`/`GLH`) |
| `HIS` | `6.0–6.5` | Neutral (`HID`/`HIE`) or `HIP` (`+1`) | Always inspect H-bond donors/acceptors AND `pKa` within `6.4–8.4` |
| `CYS` | `8.3–9.0` | Neutral (`CYS`) | Metal-coordinated (`Zn²⁺`/`Fe-S`) or nucleophilic active-site `CYM` (`-1`) |
| `LYS` / `TYR` / `ARG` | `10.5` / `10.0` / `12.5` | `+1` / `0` / `+1` | Deeply buried `LYS` (`pKa < 8.4`) or catalytic `TYR` |
| Chain breaks (missing loops) | — | Cap (`ACE`/`NME`) or model loop | Never leave unphysical zwitterionic termini at missing-density gaps |

## Stop / Reject Conditions

- **Reject** silently stripping ligands, cofactors, or metal ions before `pKa` prediction and treating the resulting protein-only assignment as validated for a holo complex.
- **Reject** assuming standard fixed-protonation MD will "fix" a wrong ionization state via side-chain relaxation (requires constant-pH MD or separate microstate runs).
- **Stop** when active-site residues have `|pKa - pH| <= 1.0`—retain both protonation/tautomer hypotheses for sensitivity testing.

## Acceptance Output

Return target `pH`, tool/version (`PROPKA`/`PDB2PQR`/`DelPhiPKa`), full residue-mapped table of non-standard/shifted states (`chain:resnum`, predicted `pKa`, assigned `HID`/`HIE`/`HIP`/`ASH`/`GLH`/`CYM`, evidence type), terminal capping choices, and ambiguous microstates retained for testing.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-protonation-state-assessment.md)
