<!-- Authored procedural guidance; cited sources retain their own rights. -->

---
name: md-sampling-review
description: Review MD observables with exact trajectory, topology, atom selection and timebase lineage, independent output readback and conditional uncertainty diagnostics.
---

# Review MD sampling with reproducible observables

Bind the exact source structure, prepared topology/system, state, engine/version, integrator, force field, atom mapping, trajectory and scalar exports with hashes. Record step interval and physical units. State explicitly if the clock resets at a production boundary; concatenate segments by validated step/time identity rather than filenames.

Reject nonfinite or nonpositive timestep/cadence metadata before comparing tolerances. Validate finite scalar times and all unit-cell fields; a NaN difference can bypass an ordinary greater-than tolerance check.

Check atom identities and order as well as counts. Reopen trajectory coordinates independently of the producer. Name the observable precisely: selected atoms, alignment/reference, image convention, distance definition and units. Compare a sample or the complete export to an independent implementation; an oxygen-distance hydration count differs from a whole-residue or all-water-atom selection.

Separate numerical/native completion from sampling acceptance. Inspect drift, window disagreement, correlation and block-width sensitivity. Report omitted tails and retained-window means. Block SEM and effective-frame diagnostics are conditional on stationarity. Constant observables, repeated segments or different observables do not demonstrate independent samples.

Seeded trajectories sharing a minimized structure are distinct stochastic trials, not independent equilibrated starts. A short successful run validates the mechanics and provenance available for that interval; it does not establish equilibrium, binding stability, kinetics or force-field accuracy. Fixed-volume runs also do not validate pressure equilibration.

Use a separately authorized compatible trajectory reader and validate the actual format, selection/mapping, time/units and supported box/coordinate scope. Public citation metadata identifies original sources; it contains no DCD reader, runtime recipe or native result.
