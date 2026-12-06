---
name: namd-production
description: "Prepare and check a NAMD dynamics segment using a verified topology and equilibrated state, a compatible CPU or GPU build, and readable trajectory/restart outputs."
---

# Prepare and review NAMD production dynamics

1. Use the agreed final relaxation state and verify the PSF, parameters, coordinates, velocities and periodic cell. Freeze ensemble, timestep, constraints, target step, seed or replica identity, and log and trajectory frequencies.
2. Select the documented launch method for the actual NAMD binary and its CPU, GPU-offload or GPU-resident mode. Check feature compatibility with the configuration. Inspect the effective GPUresident setting as well as the executable build; a GPU-enabled NAMD build runs GPU-offload by default when GPUresident is off. Check the selected mode's feature support before changing it.
   Assign a unique output prefix and retain the command, machine version and resource binding.
3. Check the native starting and ending steps, energy records and warnings. Verify readable DCD output if expected, matching topology and atom order, restart coordinates and velocities, and final XSC cell state for periodic runs. Compare expected duration and stride with observed output. The documented DCD coordinate output excludes initial positions, so derive expected frames from the actual write schedule.
   In GPU-resident mode, TEMPAVG/pressure averages use a window over output samples rather than the offload/CPU interval averages; inspect the backend and movingAverageWindowSize before comparing traces.
4. Use the restart skill for a continued segment and the sampling skill before interpreting observables. State what the runtime evidence actually covers.

## Decisions carried into this core

Bind the final relaxation state and each output segment to the exact parent PSF, parameter files, coordinate/velocity/XSC write, restraints and physical clock. A bounded periodic restart demonstrates continuation mechanics, not production equilibration. Preserve elapsed simulation time separately when a new protocol deliberately resets its local step origin.

Source-backed production modes and bounded NAMD3.0b6 CPU periodic restart; not direct production/equilibration qualification.

## Version and method applicability through 2026-11-29

Compare the actual build and features with the [3.0.3 announcement](https://www.ks.uiuc.edu/Research/namd/3.0.3/announce.html), dated July 23, 2026. It documents spinAngle extended-Lagrangian wrapping and GPU-offload GBIS fixes, and incorporates earlier conditional Colvars applied-force, GPU-resident SMD and pressure fixes. Identify the exact CV/options and backend before accepting a biased or membrane trajectory.

CV value-only postprocessing is distinct from applying its forces. Preserve historical NAMD/GaMD mechanics and failed results; unrelated fixes do not establish their invalidity or automatically qualify a new build.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/namd-production.md)
