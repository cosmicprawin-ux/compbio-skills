---
name: equilibrium-solvation-free-energy-review
description: "Check hydration or solvation free-energy window data for lambda ordering, observable units, estimate direction, BAR/TI consistency and evidence of convergence."
---

# Review equilibrium solvation free energy

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Identify the transferred chemical species, solvent, force field, temperature and endpoint conventions. Hydration is the gas-to-water direction. A native annihilation path or solvent-to-gas decoupling can require reversing the estimate. Verify what happens to intramolecular interactions and the long-range terms using the resolved run inputs.
2. Check that all state labels, lambda components and foreign-state energy columns correspond to the same schedule. Compare the temperature and units across windows. Require the data needed by the selected estimator: finite derivatives for TI, or the appropriate cross-evaluated reduced potentials/energy differences for BAR or MBAR. A derivative is not a prerequisite for an energy-based BAR/MBAR estimate. When a difference-to-origin representation is used, check that its self difference is zero and every adjacent BAR pair has the required two-direction samples.
3. Apply a documented equilibration and decorrelation policy before production estimation. Run BAR or MBAR and inspect phase-space overlap and effective sample counts. With both derivatives present in this GROMACS profile, integrate each over its own lambda component and sum for TI. Record the estimator input schema, analysis window and signs.
4. Report timing, uncertainties, independent repeats and sensitivity to equilibration, window length and schedule resolution. Treat BAR and TI agreement as a diagnostic. Report extreme gaps, forward/reverse disagreement or noisy windows with the affected lambda indices. Preserve source TPRs and any analysis rejects.

## Additional decision checks

- For equilibrium overlap, decorrelation and replicate disagreement, read [Equilibrium overlap, decorrelation and replicate disagreement](../../../../references/guide-2b74ddae1c1b9ce8.md). Separate equilibration, correlation treatment, adjacent-state connectivity, effective samples and repeat consistency from the final estimator.

These checks preserve the original native/evidence scope.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/equilibrium-solvation-free-energy-review.md)
