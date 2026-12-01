---
name: namd-equilibration
description: "Review an initial or continued NAMD relaxation stage by checking velocity state, temperature and pressure coupling, restraints, and periodic restart outputs."
---

# Equilibrate a NAMD system

1. Match the PSF and coordinates, then decide whether to initialize or continue velocities. For a new dynamics stage, choose the documented temperature initialization. A compound Tcl workflow can use reinitvels after minimization. Continue from a compatible binary velocity file only when carrying an existing dynamics state.
2. Specify the target ensemble, timestep, temperature coupling and optional pressure coupling for the intended boundary conditions. Record fixed atoms, restraints or staged restraint changes and their exact reference files.
3. Use a stage-specific prefix for log, coordinates, velocities, trajectory and cell state. Inspect actual temperature, energy and box or volume traces, and note any drifts, integration issues or unresolved equilibration criteria.
4. Verify the saved binary output counts and exact periodic XSC step before passing the final state to production.

Initialized periodic dynamics or a restart readback does not establish independent stage-by-stage equilibration. Review the actual restraint, thermostat/barostat, state continuity and stationarity evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/namd-equilibration.md)
