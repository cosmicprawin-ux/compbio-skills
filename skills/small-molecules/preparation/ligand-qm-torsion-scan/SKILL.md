---
name: ligand-qm-torsion-scan
description: "Audit mapped ligand scans and compatible conformer/DFT energy interpretation."
---

# Verify a ligand QM torsion scan

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Fix the molecular graph, atom mapping, protonation, charge, spin and stereochemistry. Select four distinct atoms connected by three bonds. Check the central bond and any ring constraints before rotating it. Preserve the input coordinate, method and runtime versions.
2. State whether each angle uses a rigid geometry or constrained relaxation. For a relaxed scan, constrain the torsion while optimizing other coordinates, and verify the final angle, optimization convergence and SCF convergence at every point. Consider multiple starting conformers when branches can differ.
3. Record the electronic-structure method, basis, dispersion, solvent model and numerical criteria with each energy. Inspect close contacts, discontinuities, duplicate angles and scan endpoints. Report original Hartree energies and relative values with the exact conversion used.
4. Check periodic equivalence where applicable and preserve failed outputs for diagnosis. A coarse low-level scan tests mechanics. Force-field fitting additionally needs suitable reference accuracy, subtraction of the force field's other energy terms and independent validation of the fitted parameter.

## Additional decision checks

- For qm torsions beyond rigid low-level scan, read [public source metadata](../../../../citations/by-skill/ligand-qm-torsion-scan.md). Distinguish rigid single-point scans from constrained relaxed scans and force-field fitting.

These checks preserve the original native/evidence scope.

## Conformer and thermodynamic interpretation

A coarse rigid HF/STO-3G scan remains a mechanics check.

Justify conformer coverage before high-level ranking and consider starting-conformer branches. Inexpensive generation energies are not reliable final populations by default. Assess single-reference DFT applicability; possible multireference character needs specialized assessment (MC-Q02).

Declare E, H or G and align method/solvent/geometry/temperature/reference state. Electronic energies alone are not finite-temperature free energies. In a thermodynamic ledger retain every signed correction and species convention; no fixed per-reaction standard-state addition independent of stoichiometry (MC-Q03).

Return scan validity separately from population, force-field-fitting and experimental claims. Basic molecular DFT guidance does not qualify protein QM/MM, arbitrary spin states or excited states.

[Source-located decisions](../../../../references/guide-d38f5d0a06400095.md) · [public source metadata](../../../../citations/by-skill/ligand-qm-torsion-scan.md)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-qm-torsion-scan.md)
