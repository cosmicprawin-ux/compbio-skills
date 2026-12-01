---
name: gromacs-production
description: "Prepare and review a GROMACS production TPR, launch profile, and trajectory, energy and checkpoint outputs from a compatible equilibrated state."
---

# Prepare and review GROMACS production dynamics

1. Confirm the prior equilibration handoff and match its coordinates, topology, local .itp files and checkpoint. Freeze production MDP, effective ensemble, timestep, duration, logging, trajectory, energy and checkpoint policy. Distinguish a new replica from a continued segment. Check that the thermostat/barostat produces the requested ensemble. GROMACS 2025.1 discourages Berendsen temperature coupling for new production and states that the Berendsen barostat does not generate the correct thermodynamic ensemble. Preserve such settings for deliberate historical replication with their statistical limits. Use a compatible canonical thermostat and, for NPT, a pressure coupling method with the required fluctuations.
2. Build and inspect the exact grompp deck or reuse a checked TPR from the producing job. Record executable/version and feature compatibility; use a unique output prefix. Resolve runtime resources and actual-work monitoring through the execution layer.
3. Verify the final step and time from the log and checkpoint. Inspect the trajectory, energy file and replica metadata, including selection, output stride, box and discontinuities. Retain input hashes, command, actual runtime and any warnings.
4. Record the tested scope. Use the continuation procedure for a stopped run, and evaluate sampling independently from launch success.

## Decisions carried into this core

Retain a stage receipt with exact topology/include, parent coordinates/checkpoint, restraint, velocity and clock identities. Report physical elapsed time separately from any local step reset. The earlier 40-step accelerator run is a launch/output check; the later short NVT/NPT readback is a state-handoff check. Neither fixes a production duration or establishes sampling adequacy.

40-step A100 launch/output smoke and short-stage mechanics; not production sampling, duration or universal hardware qualification.

## Version and method applicability through 2026-11-29

Record the exact patch and CPU/GPU/PME path. The [2026.4 fixes](https://manual.gromacs.org/documentation/2026.4/release-notes/2026/2026.4.html) include incorrect forces in experimental GPU nonbonded free energy with sc-power=2, stale shift vectors with GPU domain decomposition/changing cells, and missing PME contributions in some written force outputs. Check actual applicability before reusing affected results. The 2026 and 2025 series are supported at this cutoff; preserved older illustrative case retain their historical scope. Neither a supported version nor experimental acceleration certifies the requested Hamiltonian or sampling.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-production.md)
