---
name: protein-batch-active-learning
description: "Use when proposing a finite batch of protein variants using measured labels, a surrogate model and a declared screening budget."
---

# Select budgeted and diverse protein batches

Require an explicit candidate domain: immutable IDs, full protein background and mutation mapping, sequence constraints, known synthesis/assay eligibility, and fixed representation identity. Join features and labels by IDs. Treat missing or not-yet-measured labels as unavailable, not zero or inactive. Fit preprocessing on observed training data only; do not learn label-dependent transforms from the pool or test.

Declare the total measurement budget, including initial screens, repeated measurements, controls and failed assays as appropriate. Record how the external method defines its budget: the captured ALDE README excludes the initial random samples from its budget parameter. Keep batch size and number of rounds explicit; they are not interchangeable at fixed total cost.

Fit the surrogate using only observations available at that round. Choose an acquisition aligned with optimization or learning. Greedy predicted value, uncertainty exploration, expected improvement and random selection are useful comparisons. Specify minimization/maximization and the numerical parameterization: the local helper's UCB coefficient multiplies standard deviation directly; it must not be assumed equivalent to another library's beta convention.

Apply diversity and feasibility in the declared sequence/feature space. Document feature scaling, distance and whether diversity is within a batch or relative to previous measurements. Exclude already observed, sealed-test, duplicate and infeasible IDs. If a hard diversity constraint leaves too few candidates, return a shortfall rather than silently violating it.

Freeze the proposed batch before obtaining labels. Ingest results with assay/round/plate lineage, quality flags, failure reasons and replicate handling; retrain only after the round closes. Report the batch, acquisition/constraints, budget ledger, observed-only model version, seeds and shortfalls. A proposed sequence is not a validated improved protein. Checks of GP/acquisition primitives do not establish correctness of a complete active-learning system or a wet-lab round.

## References and qualification

Read [public source metadata](../../../../citations/by-skill/protein-batch-active-learning.md) for the captured versions, source-specific cautions and validation scope. Runtime reproduction belongs in the separate execution package.

## Practical result and retained limits

Hand off a frozen batch with immutable sequence/background IDs, observed-only model/feature state, acquisition direction/parameterization, eligibility/diversity exclusions and a complete total-assay ledger. Reconcile ALDE budget parameters with initial random screens instead of comparing unequal totals. A diversity shortfall remains an explicit smaller batch. Calibration quality is not proof of sequential utility; keep random and greedy comparisons aligned with the declared task. Preparing or auditing a batch does not authorize synthesis, assays, label acquisition or model execution.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-batch-active-learning.md)
