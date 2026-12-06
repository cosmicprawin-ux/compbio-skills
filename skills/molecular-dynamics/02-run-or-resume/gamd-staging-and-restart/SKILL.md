---
name: gamd-staging-and-restart
description: "NAMD total-boost GaMD stages, statistics validation, frozen-boost readback and statistics-aware restart."
---

# Gamd Staging And Restart

## Runtime and stages

Select a NAMD build that implements the declared GaMD method and restart format; resolve the exact executable and resource profile through execution guidance. The collected manual is 3.0b5; exact runtime evidence is retained. NAMD units are kcal/mol, Å and fs.

1. Require matched PSF, parameters, periodic cell, binary coordinates/velocities and clock. Record any reset of the protocol origin explicitly; restarting clock numbering is not continuation of an existing GaMD boost/statistics state.
2. Enable accelMD and accelMDG; use accelMDdihe off/accelMDdual off for total-only boost. Tested iE1, sigma0P6 kcal/mol, cMD precollection50/cMD end200, GaMD preparatory50/equilibration total200, frozen boost after400; dt2 fs, 310 K Langevin NVT, PME/every-step full electrostatics. These stage lengths are engineering-only.
3. Select cumulative or resetting statistics according to the actual NAMD method/version and inspect the validity bounds of the resulting E/k state. A short nonequilibrated stage can produce invalid boost parameters.
   Review the manual's window guidance (including atom-count-dependent choices such as roughly4*natoms where applicable) and use enough sampling; a failed short case does not justify a universal ban on positive windows.

## Saved state and restart

Retain coordinate, velocity, periodic-cell/clock and GaMD boost/statistics state from the same boundary. accelMDGRestartFile selects a statistics input; inspect actual output naming instead of assuming that selector renames generated files. Preserve an unchanged input-statistics copy and verify the complete matched state before continuation.

Set firsttimestep to the actual saved GaMD protocol boundary, enable accelMDGRestart, and point accelMDGRestartFile to the matching saved statistics. The historical fixture resumed at step 600 and ended at 700. Require the native READ FROM RESTART FILE message, matching potential/boost at the boundary, unchanged frozen parameters and the requested final step.

The old source clock and new GaMD protocol clock must remain distinguishable.

It rejects wrong-engine, missing, malformed, nonfinite or changed frozen statistics and wrong clocks.

## Physical and numerical gates

Require a finite nonzero frozen boost, 0<k0=k*(Vmax-Vmin)<=1 and Vmax<=E<=Vmin+1/k. Compute deltaV=0.5*k*max(E-V,0)^2 against native dV using full-precision saved coefficients and the high-precision ENERGY potential field. Rounded aMD POTENTIAL/log coefficients can generate false discrepancies. Flag failed bounds even when the engine exits successfully.

A separately chosen implementation reports normalized-weight concentration from exp(deltaV/(kB*T)), with kB=0.00198720425864 kcal/mol/K at the tested 310 K. This descriptive ESS does not assume frames are independent and does not validate cumulant expansion, Gaussianity or reweighting. Before free-energy claims inspect temporal correlation, anharmonicity, bin support, independent runs and sensitivity.

Biased elapsed simulation time is not an unbiased transition rate.

## Decisions carried into this core

Preserve the actual weak-weight-concentration result with the successful native boost/restart checks: the cumulative-statistics illustrative case gave descriptive weight ESS about 2.2604 across 31 correlated frames. This is not an independent sample count or an accepted reweighting result.

Retain failed positive-window parameter bounds, distinguish adaptation from frozen production and name the intended reweighting approximation before free-energy interpretation.

NAMD total-only cumulative-statistics frozen-boost mechanics and bounds; failed short resetting-window state retained; no validated Gaussian/cumulant reweighting.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gamd-staging-and-restart.md)
