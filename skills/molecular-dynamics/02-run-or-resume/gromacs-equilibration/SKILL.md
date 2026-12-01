---
name: gromacs-equilibration
description: "Build and verify a GROMACS relaxation stage after minimization, including velocity initialization, restraints, coupling, and next-stage checkpoint handoff."
---

# Equilibrate a GROMACS system

1. Inspect the minimized coordinates and their exact topology. Set the target ensemble, temperature, pressure if applicable, coupling groups, restraints and stage duration. Preserve the restraint reference used with grompp when restraints are active.
2. For an initial dynamics stage with no velocities, choose the documented initialization and record the seed and temperature. For a subsequent stage, carry the matching prior checkpoint via grompp -t as appropriate and leave gen-vel off. Review continuation and constraint behavior for the selected integrator and stage. Passing a checkpoint to grompp -t supplies full-precision coordinates/velocities; preserving the applicable coupling state also requires passing the matched checkpoint to mdrun -cpi. A deliberately changed ensemble is a new stage whose altered state must be recorded.
3. Build a distinct TPR and retain the effective MDP per stage. Review temperature, density or box volume when applicable, energy, restraint behavior and warnings at the intended cadence. Assess stationarity for the planned use with explicit criteria.
4. Verify the final time, cell, coordinate/topology correspondence, checkpoint and trajectory or EDR readability. Create the production handoff from the verified final stage. For a new NPT protocol, choose a barostat that generates the intended ensemble. In GROMACS 2025.1, C-rescale supports relaxation and production; Parrinello–Rahman can show large initial oscillations when the starting pressure is far from target. The Berendsen barostat lacks correct volume fluctuations. Its stable-looking density trace cannot qualify NPT ensemble statistics.

## Decisions carried into this core

Bind each TPR to parent coordinates/checkpoint, topology/includes, restraint reference, velocity policy and physical time origin. Changed-stage inputs may reset local steps while carrying physical state; inspect actual checkpoint time representations instead of assuming an array shape.

Short native NVT/NPT state-handoff/readback including velocity carriage; not equilibrated production.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-equilibration.md)
