<!-- Authored procedural guidance; cited sources retain their own rights. -->

---
name: well-tempered-metadynamics
description: Run and audit gridded GROMACS Colvars well-tempered distance metadynamics,
  including hill history, checkpoint bias continuity and native units.
---

# Well Tempered Metadynamics

## Runtime and scope

Bind actual GROMACS/Colvars versions, CV definition, group/atom identity, PBC treatment and declared unit system before biasing. For version-specific configurations such as GROMACS2025.1/Colvars2024-11-14, inspect the matching syntax, grid and restart semantics; this does not establish PLUMED or another engine coupling. At restart require compatible coordinates/clocks, ordered unique hill history and unchanged boundary bias. Missing hills or reset bias is a failed continuation, not successful sampling. Part-specific hill/trajectory files and backups may differ from ordinary trajectory append behavior. Separate syntax/environment failure from scientific input failure; do not generalize one failure to all implementations.

## Bias setup and units

- CV width/grid spacing0.001nm, lowerBoundary1.0 and upperBoundary2.0nm.
- gaussianSigmas0.01nm, hillWeight0.2092kJ/mol, newHillFrequency10.
- wellTempered on, biasTemperature1200K, useGrids on, keepHills on.
- Output CV, applied force and bias energy each step; write the hills trajectory.

A chosen CV and visible transitions do not establish completeness of sampling. Check CV sensitivity, hidden barriers, restraints and reweighting support before scientific use.

## Restart acceptance gate

Snapshot first-part md.cpt, TPR and all md* outputs before a length-only convert-tpr extension. Resume the matching checkpoint with identical bias and CV settings. GROMACS stores Colvars state in its checkpoint; do not assume coordinates alone retain the bias.

## Independent audit

It expects four-column tables: step/CV/applied-force/bias-energy and step/hill-center/sigma/weight. Defaults describe only the recorded1–2nm,0.001nm grid.

Require monotonically ordered unique hills, matched restart coordinates/clocks and unchanged bias at the boundary. For this version, grid output uses the containing bin center:
    q=lower+(floor((s-lower)/spacing)+0.5)*spacing
a separately chosen implementation independently sums Gaussian energy and its negative derivative at q, and checks well-tempered hill weights using prior grid bias and R*deltaT. Do not compare a grid-bin output to the analytic potential at a different continuous coordinate and call that an implementation error.

Preserve grid resolution as a numerical approximation. Continuous-potential resolution sensitivity, PMF convergence, reweighting and physical kinetics are untested; short biased trajectories cannot establish them.

## Additional decision checks

- For enhanced-sampling interpretation and reweighting, read [Enhanced-sampling interpretation and reweighting](../citations/by-skill/well-tempered-metadynamics.md). Retain the full bias/boost/exchange protocol, state identity and adaptation history.
