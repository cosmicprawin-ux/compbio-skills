---
name: covalent-inhibitor-kinetics-review
description: "Review covalent/time-dependent inhibitor rate units, progress curves and two-step parameter identifiability while separating kinetic behavior from proof of covalent engagement."
---

# Review covalent-inhibitor kinetics

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Retain assay, activity, molecule, target and source identifiers together with rate name, value, relation and units. Interpret dimensions before comparing records: first-order inactivation rates and second-order efficiencies are distinct even when a database uses the same endpoint label.
2. Review progress-curve normalization, signal drift, enzyme/substrate/inhibitor depletion, free versus nominal inhibitor and inhibitor preincubation. A fitted decay rate is model-dependent; time dependence can also arise from slow reversible binding or artifacts.
3. For the simple saturable two-step model, retain the concentration range and assumptions behind kobs = kinact*I/(KI+I). Substrate competition and other assay mechanisms may change apparent parameters. In the steady-state two-step mechanism, KI=(koff+kinact)/kon; it approaches the reversible-complex dissociation constant koff/kon only under an appropriate rapid-equilibrium limit. Preserve the author's KI definition rather than labelling every fitted KI an equilibrium affinity.
4. Assess whether the concentration range supports curvature/saturation before reporting kinact and KI separately. Low-concentration data may identify only an efficiency-like slope; a numerical optimizer returning two values is not proof of identifiability.
5. Preserve censoring and unsupported units. Do not convert concentration endpoints or IC50 into rate constants.
6. Require separate experimental evidence for covalent engagement and irreversibility, such as appropriately interpreted adduct/structural and recovery experiments. A reactive motif or time-dependent curve alone is insufficient.

Check the actual kinact record schema, dimensions and assay/model context. If fitting supplied progress data, declare the analytical/two-step model and inspect saturation, residuals and identifiability. Generated curves and arithmetic controls are not experimental kinetics or covalent-engagement evidence.

## Additional decision checks

- For selectivity and covalent engagement evidence, read [public source metadata](../../../../citations/by-skill/covalent-inhibitor-kinetics-review.md). For selectivity and covalent kinetics bind assay conditions, concentrations, timing and endpoint dimensions.

These checks preserve the original native/evidence scope.

## Assay-specific evidence interpretation

- **SD-15** — Choose the kinetic treatment from assay timing: direct modification, continuous activity, simultaneous-incubation endpoint or inhibitor pre-incubation endpoint; retain substrate and inhibitor carryover conditions. The guide describes assay-dependent analyses; this revision neither reproduces EPIC-Fit nor infers covalent engagement from time dependence alone.

The source-derived additions retain their original limits in [paper decisions](../../../../references/guide-8a46288c4a3d9781.md). Existing controls do not reproduce paper experiments or establish biological accuracy.

## Historical qualification

Keep rate dimensions, assay concentration/timing and endpoint context explicit. Analytical exponential/two-step controls do not validate experimental progress data or covalent engagement. Preserve censored/missing panel cells and require comparability before a selectivity inference.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/covalent-inhibitor-kinetics-review.md)
