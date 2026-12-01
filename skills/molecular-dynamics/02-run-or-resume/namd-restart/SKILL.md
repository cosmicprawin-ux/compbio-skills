---
name: namd-restart
description: "Audit a NAMD PSF-based binary restart and prepare a CPU continuation. Use when matching the topology, coordinate and velocity files, extended system cell state, and producing step, or when engine-specific restart files may have been mixed."
---

# NAMD restart

1. Identify the original NAMD run and checkpoint batch. Match the exact PSF and starting PDB to the binary `.coor`, binary `.vel`, and `.xsc` from the same write. Use the producing log and a trusted receipt. A `.coor` or `.vel` binary header supplies an atom count. The restart step comes from the log and `.xsc`.
2. Compare the PSF and PDB atom order, binary atom counts and byte order, boundary mode, XSC step, and recorded digests. Route GROMACS TPR/CPT and Amber topology/restart files to their respective engine workflows. See [public source metadata](../../../../citations/by-skill/namd-restart.md) for the receipt and tested scope.
3. For a PSF-based continuation, retain `structure` and `coordinates` and use the matching `binCoordinates` and `binVelocities`. Supply the matching periodic XSC as `extendedSystem` and set `firsttimestep` to the producing restart step. Preserve the force field and dynamics settings. Omit fresh velocity generation and minimization. Stage the files and use a fresh output prefix.
4. Treat `preflight_verified` as a file-identity result. For a live restart, require the engine log to show the expected first and final steps and verify the new coordinate, velocity, and XSC outputs. Record the actual engine build. No staging wrapper or native restart result is bundled.

## Decisions carried into this core

COOR and VEL share a binary layout (four-byte atom count plus three doubles per atom); matching counts cannot establish their roles. Use role-specific producer digests and byte order. The tutorial restart write is at step 2500, whereas later final outputs are at 2600: an otherwise readable later XSC must not be mixed into the earlier checkpoint set. Collect any extra restraint/enhanced-method state before extending that method.

7051-atom UIUC periodic binary state at2500→2510 on NAMD3.0b6CPU; other features need their own saved state.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/namd-restart.md)
