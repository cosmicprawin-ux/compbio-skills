---
name: free-energy-bar-audit
description: "Audit signed BAR data and estimator-specific convergence diagnostics without promoting arithmetic agreement to sampling acceptance."
---

# Audit signed BAR data and estimator-specific convergence diagnostics without promoting arithmetic agreement to sampling acceptance

Identify whether input is equilibrium neighbor-state energy differences or work from explicitly driven protocols. Do not silently pool those ensembles. Bind forward/reverse definitions, temperature, energy units, physical leg, repeat, snapshots and producing Hamiltonians. Preserve the frozen equal-count BAR illustrative case's matching policy; other sample counts require their estimator's correct count terms.

Inspect completeness, finite values, equilibration and correlation before computing or interpreting estimates. For equilibrium BAR/MBAR examine neighbor energy-distribution support/connectivity. For TI inspect derivative behavior and quadrature/lambda resolution separately; an overlap matrix does not certify TI integration. Cross-estimator agreement is a diagnostic, and disagreement can arise from either sampling or interpolation rather than one estimator being the automatic authority (MD-F01).

Inspect forward/reverse cumulative estimates, block sensitivity and independent repeat/leg results. Time-reversed plateaus that develop a trend as earlier data are included warn about nonequilibrated data; absence of that trend cannot reveal unseen states. Preserve missing-overlap windows and cumulative disagreement as failures even when final BAR arithmetic is reproduced (MD-F02).

Treat published overlap values and trajectory-to-correlation-time ratios as context-dependent examples, not universal acceptance thresholds. Report units/sign conversions once, estimator assumptions and any warnings. Retain failed convergence from inherited archives: reproducing the historical cycle does not reverse its rejection.

Return signed estimates per leg/repeat and cycle, uncertainty/covariance convention, retained data, missing-input/overlap failures and separate arithmetic versus sampling conclusions. Driven-work inference additionally requires the protocol assumptions in the [nonequilibrium-work workflow](../nonequilibrium-work-batch-audit/SKILL.md).

[public source metadata](../../../../citations/by-skill/free-energy-bar-audit.md) · [public source metadata](../../../../citations/by-skill/free-energy-bar-audit.md) · [Portable numerical controls](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/ensemble-numerical-controls/SKILL.md)

For Amber TI eligibility bind native per-state MDOUT records to the actual lambda decks, topology and leg; launcher diagnostics do not supply scientific state outputs. [TI and nonequilibrium conditional details](../../../../references/guide-2b74ddae1c1b9ce8.md)

For a PyMBAR 4 MBAR calculation, require a K-by-N reduced-potential matrix with one column per retained configuration evaluated at every required state, and a K-element sample-origin count vector whose sum is N. Apply a chosen configuration keep mask to the same columns across all state rows, then recompute retained counts by origin state. Preserve state-contiguous sample ordering, or supply matching x_kindices when columns are interleaved or reordered, so native bootstrap resampling uses the actual origin state. A zero-sample evaluation state can have N_k=0. Reject an incomplete energy matrix until a compatible estimator/input representation is established; independent row filtering or zero-filling missing energies changes the problem.

For common-temperature molar NVT potential energies, form u=U/(RT) with consistent energy units. More general ensembles require their full reduced potential and state-specific thermodynamic parameters. PyMBAR returns dimensionless Delta_f[i,j]=f_j-f_i; a common-temperature physical difference uses RT times that result. Preserve the dimensionless result and the state definitions when a single-temperature conversion is inapplicable. Request uncertainty explicitly when needed and check whether dDelta_f was returned. detect_equilibration yields t0, g and an effective sample estimate; subsample_correlated_data yields retained indices. Apply those indices consistently to energy columns and origin labels. [PyMBAR 4.0.3 input and result contract](https://pymbar.readthedocs.io/en/4.0.3/mbar.html) · [Timeseries return values](https://pymbar.readthedocs.io/en/4.0.3/timeseries.html)

[Source-located decisions](../../../../references/guide-261257653f57db03.md) · [public source metadata](../../../../citations/by-skill/free-energy-bar-audit.md)

Source materials and tools retain their own rights.

## Version and method applicability through 2026-11-29

Bind the PyMBAR major version to extraction. In [PyMBAR 4](https://pymbar.readthedocs.io/en/4.0.0/moving_from_pymbar3.html), use compute_free_energy_differences and named Delta_f/dDelta_f dictionary entries, and other_estimators.bar for BAR; timeseries uses snake_case while retaining its own return patterns. Do not blindly tuple-unpack a v4 estimator or copy old camelCase calls. Later 4.1/4.2 releases fix selected correlated-data/bootstrap behavior and permit runtime JAX disabling; none establish overlap or convergence. Keep old native/independent estimates and rejection evidence pinned to their original analysis context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/free-energy-bar-audit.md)
