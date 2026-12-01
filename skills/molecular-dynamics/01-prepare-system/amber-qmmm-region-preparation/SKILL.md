---
name: amber-qmmm-region-preparation
description: "Prepare an Amber QM/MM region with explicit chemistry, embedding and boundary contracts; audit native region readback without inferring catalytic accuracy."
---

# Prepare and audit an Amber QM/MM region

Define the intended chemical/electronic state before selecting atoms: exact topology/coordinates and identities, reaction or property, protonation/redox state, QM method, formal QM charge and spin. Do not derive formal charge by rounding an MM partial-charge sum.

## Choose the partition and coupling

Use [source-located QM/MM decisions](../../../../references/guide-5d94be3deec09503.md) with the actual implementation documentation.

- Include chemically active groups needed for the intended property. Keep a covalent boundary away from bond-making/breaking and conjugated/polar chemistry when a suitable partition is feasible. An aliphatic C–C cut is a conventional safer choice, not a proof of accuracy or a universal prohibition of other boundary schemes.
- State additive/subtractive energy bookkeeping and which bonded/nonbonded cross interactions remain. Avoid double counting; if a capped subsystem is subtracted, record how its caps/parameters enter each term. Comparing absolute energies from different QM partitions is not a method-accuracy test.
- Name the actual embedding. Mechanical coupling through fixed charges, polarization of QM density by MM charges, and mutually polarizable coupling make different physical claims. Do not infer embedding from the program name or a converged SCF.
- At every cut record QM/MM frontier atoms, link-atom placement/mapping, MM charge removal/redistribution and force projection. Nearby point charges can overpolarize a capped QM density; preserve the implementation's charge treatment and boundary sensitivity.
- Historical bond-distance heuristics in the review depend on bonded-coupling ranges and the chosen boundary method. They are not a universal minimum-region rule. Region-size/boundary sensitivity and independent method/reference tests remain necessary for a scientific accuracy claim.

## Preserve preparation checks

Require nonempty unique in-range atom indices, explicit integer charge/spin and a chemically justified capped electron count. For hydrogen caps, the bookkeeping is the sum of QM nuclear charges plus cap nuclear charges minus the formal QM charge; check electron/multiplicity compatibility. Passing parity is necessary bookkeeping, not proof of a chemically appropriate electronic state or Hamiltonian support.

Derive all crossing bonds from the topology and compare selected-atom order, atom count, coordinates, boundary pairs and cap positions with native readback. Require documented SCF convergence and finite relevant energies, and retain the charge-adjustment receipt. Distinguish an all-QM comparison with no links from an embedded region.

The existing helper is qualified only for its declared C–C hydrogen-cap preparation profile. Do not automatically alter charge/spin, delete charges or move a boundary solely to make a failed calculation run.

Return a chemistry/partition/embedding ledger and preparation audit with unresolved accuracy questions. The prior methyl-region and all-QM one-cycle AM1 examples establish atom/cap/readback arithmetic only; they do not demonstrate geometry convergence, reaction barriers, metal chemistry, free energies or arbitrary-region validity.

Exact historical runtime parameters, cap distance, helper invocation and illustrative case paths belong in the separate execution/profile records linked by [public source metadata](../../../../citations/by-skill/amber-qmmm-region-preparation.md).

## Portable execution

Use the separately staged [observable-fit-review-execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/scientific-workflows/scientific-analysis/observable-fit-review-execution/SKILL.md) for supplied fit artifacts or [peptide-method-execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/peptide-method-execution/SKILL.md) for QM/learned-potential evidence. These execution skills do not establish the scientific assumptions above.

## Decisions carried into this core

For the retained Amber helper, indices are 1-based Amber atom IDs. Its native carbon-boundary illustrative case uses a hydrogen cap at 1.09 Å along the QM-carbon to MM-carbon direction, adjust_q=2 and a one-cycle AM1 preparation check. These are versioned profile choices, not universal boundary parameters. Preserve the explicit native cap/charge receipt and unsupported-boundary rejection rather than silently transferring this profile to metal, aromatic or heteroatom boundaries.

22-atom capped-alanine AM1 methyl C–C hydrogen-cap/all-QM preparation checks; not arbitrary chemistry, geometry convergence or catalytic accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-qmmm-region-preparation.md)
