---
name: complex-preparation-native-handoff
description: "Use when validating a freshly built complete complex through solvation, native minimization and a topology-bound coordinate handoff."
---

# Complex topology and coordinate handoff

Start from an approved assembly/component/state/parameter receipt. Keep pre-construction, constructed, solvated, minimized and later-stage coordinates distinct. Record all modeled atoms and expected changes, including added hydrogens, terminal atoms, waters and counterions.

Reopen the exact generated topology and coordinates with the intended engine/reader. Validate composition, charge, atom order, connectivity and the periodic cell. Equal atom counts alone do not establish correspondence. Native builders can reorder solvent after solutes; derive the mapping from the actual topology and source identity/coordinates, rather than fixed per-input block offsets.

Detect restart format by signature/content rather than suffix. Bind the minimized restart to its producing topology and export convenience coordinates from that restart. Independently compare atom names/order and coordinate precision after export. Do not label a PDB written before minimization as the minimized state.

For periodic mechanics, declare compatible solvent/ions, cell geometry and cutoff settings. Preserve warnings and minimizer energy/gradient/step reports. A capped minimization that returns finite coordinates establishes neither convergence nor equilibration. Retained-water occupancy/orientation and chosen protonation may still need further work.

A builder can leave an empty partial file after a fatal error; file existence is not success. Return accepted and rejected artifacts, native runtime, exact stage and remaining scientific limits.

Read [public source metadata](../../../../citations/by-skill/complex-preparation-native-handoff.md) for source-specific contracts and tested limitations. Use the separate execution profile for runtime and commands.

## Retained waters across construction stages

Validate declared retained-water identities again after ion placement and solvation, using the actual periodic initial coordinates and residue roles. A water-to-ion replacement can preserve similar counts while deleting an intended water. Derive the periodic atom map explicitly; dry-topology indices cannot be assumed valid after ions or solvent are reordered.

In the tested correction, installed Amber 24 help distinguishes random solvent replacement from addIons2, which treats solvent and solute alike. The accepted construction uses addIons2 on the dry assembly containing retained waters, then solvates. This is an explicit construction constraint, not evidence that the water sites remain occupied at equilibrium. Verify retention rather than assuming the command guarantees it.

Bind every declared retained water/component to the periodic initial topology and carry that verified map into later coordinates. Reject missing/reassigned components for a full-retention claim; preserve failed attempts and explicit protocol changes separately.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/complex-preparation-native-handoff.md)
