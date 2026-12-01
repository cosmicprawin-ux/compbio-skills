---
name: amber-production
description: "Review and prepare a production MD stage in Amber using an equilibrated state, pinned engine inputs, and auditable output settings."
---

# Prepare an Amber production run

1. Use the approved equilibrated state and compatible prmtop. Verify atom ordering, box, velocities and elapsed time, or document why a new independent initialization is appropriate. Select a supported sander or pmemd build for the specified features.
2. Freeze the ensemble, temperature, pressure where applicable, restraints, timestep, constraints, seed and replica identity. Calculate intended segment time from nstlim × dt. Save ntpr, ntwx and ntwr with the run plan so log, trajectory and restart frequencies are interpretable.
3. Plan the exact input deck and new output paths. Keep log, trajectory and restart prefixes unique to the intended segment. Select a compatible executable through the separate execution layer.
4. Read the native log and outputs after completion. Check the effective settings, final step/time, error and warning indicators, final box and velocity state, and actual frame count. Label a functional smoke test by its actual simulated time. Use the sampling review before treating the trajectory as sufficient evidence for an observable.

## Decisions carried into this core

Export a handoff receipt with exact parent topology/state identities, finite positions, velocities, cell, effective settings and physical time origin. Preserve any stage-step reset explicitly. The archived 200-step NVT and 200-step Berendsen pressure-relaxation readbacks establish handoff mechanics; they do not qualify an equilibrated production ensemble.

Source-backed production procedure, bounded restart and short-stage readbacks; production-specific equilibrium/sampling acceptance is not supplied.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-production.md)
