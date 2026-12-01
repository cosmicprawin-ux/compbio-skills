---
name: md-sampling-review
description: "Review observable-specific MD support, learned-CV assumptions and independent IDP validation."
---

# Review observable-specific MD support, learned-CV assumptions and independent IDP validation.

Retain trajectory/topology/timebase identities, nonfinite-time rejection, burn-in sensitivity, block/replica uncertainty and the limited inherited DCD-dialect contract. Specify equilibrium structure/populations versus physical kinetics.

Record bias/MC transformations and the estimator required for the observable. Translational water MC can support equilibrium sampling under its contract but not physical exchange rates (MC-A04).

For human/learned CVs, examine hidden modes and training-trajectory information. Match the objective to state/transition/stationarity support; inspect relevant symmetry and continuity/differentiability for forces. A good projection is not demonstrated slow-process acceleration, and path initialization may bias results (MC-S01).

For IDPs compare distributions/local descriptors alongside global means. Separate fitting inputs from independent prediction tests, test sensitivity to data removal and carry experimental/forward-model error. A small fitted residual does not select a unique accurate ensemble (MC-S02). The source proof has unavailable page-anchor integrity; use its section/passage fingerprint.

Return observable-specific support while keeping model error, sampling and predictive validation distinct.

## Recover the trajectory and uncertainty contract

Bind the exact source structure, prepared topology/System, atom mapping, state, engine/integrator/force field, trajectory and scalar exports with their identities and units. Concatenate segments by validated step/time intervals, not filenames. A deliberate production-clock reset must be explicit. Reject nonfinite or nonpositive timestep/cadence metadata and nonfinite scalar times or unit-cell fields before tolerance comparisons; NaN can bypass an ordinary greater-than check.

Check atom identity/order as well as counts and reopen coordinates independently. Define the observable's selected atoms, alignment/reference, image convention, distance definition and units. Oxygen-distance hydration counts and whole-water-residue proximity answer different questions. Independently compare the export when the task requires numerical verification.

Compare within-condition trajectory variation with the between-condition effect. Distinct random-velocity trials can share an unrelaxed starting basin. Inspect drift, repeated transitions, block/replica populations and sensitivity to defensible discard intervals; an automated burn-in boundary is a candidate choice, and a final-basin selection or RMSD plateau is not global-equilibrium proof. Keep physical-model/force-field error separate from sampling precision.

For stationary observables, report autocorrelation truncation behavior or equal-physical-duration block means, vary block width, and retain the remaining block count and interval convention. Long-lag noise, unresolved block plateaus, constant observables and repeated segments do not establish independence. Return retained/discarded intervals, per-replica estimates, block/correlation sensitivity and a qualified observable-specific statement; a useful descriptive/export check can proceed while equilibrium remains unestablished.

The immutable DCD helper accepts only its documented little-endian CHARMM/OpenMM CORD dialect: 84-byte header, periodic cell, complete coordinates, no fixed-atom compression and orthorhombic cells. It converts Å to nm and AKMA time to ps; rejects malformed counts, nonfinite data, unsupported cell angles and inconsistent boundaries. Its proper-rotation RMSD returns Å from equally ordered nm arrays. Its strict 0.35 nm water-oxygen count uses supplied indices and orthorhombic minimum image. Triclinic cells, residence kinetics and reweighting require appropriate tools; rejection by this restricted helper is not rejection of those valid tasks.

For the versioned detailed native recipe and illustrative case controls, use [native procedure](../../../../references/guide-a0a165496fe404ec.md). Its runtime values retain their historical scope.

Restricted native DCD/observable lineage and bounded paper decisions; IDP proof page-anchor integrity unavailable; no equilibrium classifier or reproduced biological benchmark.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-sampling-review.md)
