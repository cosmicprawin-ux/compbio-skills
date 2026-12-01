---
name: amber-restart
description: "Audit a periodic Amber NetCDF restart against its exact producing topology and log, then verify a short PMEMD continuation. Use for mismatched or wrong-engine inputs, restart clock checks, and CPU smoke tests."
---

## Periodic Amber restart procedure

1. Identify the producing topology, control settings, log and restart by a trusted input manifest; a suffix or atom count alone is insufficient. Inspect NetCDF convention AMBERRESTART, atom count, coordinates, velocities, periodic cell and saved time. Interpret units and any NetCDF scale_factor through the reader API; Amber velocity storage uses a scale factor to convert internal time units to ps. Check whether the reader already applies it before scaling, and do not apply it twice. Require finite values and a valid periodic box; reject wrong-engine file roles.
2. Compare the saved clock with the producing log using an explicit unit/tolerance policy. Preserve a failed preflight. Nonperiodic, ASCII, replica and enhanced-method states need their own state inspection rather than being declared invalid because this periodic contract does not cover them.
3. If a continuation is authorized, stage a fresh directory with the original physical settings, irest=1, ntx=5 and a new restart output. Choose enough steps for active thermostat/barostat intervals. Record dt and intended segment length.
4. Independently read the new log and state. Require starting-time continuity and the intended final time, positions, velocities and cell. Distinguish segment-relative step counters from total physical time. An input-only audit is not a successfully executed continuation, and a short continuation is not bitwise trajectory equivalence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-restart.md)
