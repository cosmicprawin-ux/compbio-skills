---
name: constant-velocity-smd
description: "Moving harmonic distance-restraint SMD with reference-schedule, force, work and restart-continuity checks."
---

## Constant-velocity readback procedure

Bind selections, COM/atom geometry and PBC handling. Record initial reference, signed rate, spring constant and unit conventions. For a harmonic moving reference r_ref(t)=r0+v*t, inspect whether the engine uses U=k*(r-r_ref)^2/2 and scalar F=-k*(r-r_ref), and bind any reference offset/time origin explicitly. In GROMACS umbrella distance pulling, pull-coord1-init is the t=0 reference and pull-coord1-rate is in nm/ps.

If pull-coord1-start=yes, add the initial COM distance to pull-coord1-init before evaluating the schedule. Record the actual starting clock and reference when extending a driven protocol. Use the engine's potential convention and compare the signed force/bias energy with independently calculated values at aligned native times.

Check finite values, clock/grid alignment, unit conversions and exact checkpoint/output lineage. Work along a driven path is not a free-energy estimate without a separately justified nonequilibrium estimator and sampling protocol. Preserve method/output settings and distinguish the requested trajectory from illustrative parameters.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/constant-velocity-smd.md)
