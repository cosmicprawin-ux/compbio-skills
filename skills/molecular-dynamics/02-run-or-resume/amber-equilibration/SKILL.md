---
name: amber-equilibration
description: "Design or review staged Amber heating and equilibration from a matched minimized prmtop and coordinate or dynamics restart pair."
---

# Equilibrate an Amber explicit-solvent system

1. Match the minimized coordinate file to its original topology and review the minimization stopping reason. Identify whether the input carries velocities, box vectors, and an elapsed dynamics time.
2. For initial heating from a coordinate-only state, use fresh-run controls for the chosen Amber release. The archived heating example uses imin=0, irest=0 and ntx=1. Specify the temperature schedule, thermostat, intended ensemble, timestep and any position restraints. Bind the restraint reference coordinates and mask to the same atom order.
3. Carry checked velocities and periodic cell data to later dynamics stages. The archived continuation input uses irest=1 and ntx=5. In Amber 26, ntx=5 reads coordinates and velocities with ASCII or NetCDF format autodetection; irest=1 carries the input time and uses those velocities. Confirm input format and controls for the actual release and topology.
   Use pressure coupling only when the intended ensemble and cell support it.
4. Keep one input, log, and restart per stage. Check effective settings and plotted temperature, density or volume as applicable, restraint schedule, and finite energy. Record any drift or unsettled observables before declaring a production handoff.

## Decisions carried into this core

Bind each stage to its parent coordinates/restart, topology and restraint reference. Read whether checkpoint time is scalar or array in the actual schema, and record physical time separately from any local stage-step reset. A coordinate-only minimized state cannot silently be described as continued dynamics; make velocity initialization explicit.

Short heating/pressure-relaxation handoffs establish mechanics and state carriage within their observed interval, not equilibrium.

Assess stage-by-stage physical settings, relaxation and stationarity from the actual outputs. A short heating/pressure mechanics check is not general equilibrium qualification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-equilibration.md)
