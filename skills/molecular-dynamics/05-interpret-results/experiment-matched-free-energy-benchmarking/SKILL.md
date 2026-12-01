---
name: experiment-matched-free-energy-benchmarking
description: "Benchmark OpenFE binding predictions against matched equilibrium experiments with signed network estimates, uncertainty, assay roles and leakage controls."
---

Use after an alchemical protocol produces estimates and simulation diagnostics; this skill adds experimental matching and benchmark inference. Require ligand stereochemistry/protonation/tautomer and atom maps; receptor construct/state, cofactors, force field and protocol versions; experimental Kd/Ki definition, conditions, units, uncertainty/censoring and provenance; plus independent simulation repeats.

Resolve identity and experimental comparability before choosing metrics. Convert equilibrium Kd in M using DeltaG=RT ln(Kd/C_standard), with the standard concentration stated and temperature matched. K_i and Kd may differ by experimental/model context; IC50 is not interchangeable without a justified inhibition model and conditions. Preserve censored limits and multiple-assay conflicts; do not average incompatible assays to improve agreement.

Fix edge orientation: DeltaDeltaG(A to B)=G_B-G_A. Combine bound and solvent legs with documented sign conventions. Verify sign reversal and cycle closure using edge uncertainties. Infer node relative free energies with an anchored gauge and covariance; graph disconnection leaves relative offsets between components unidentified. Weighted least squares assumes specified error independence; shared legs/reused samples require covariance. Do not treat all network edges as independent benchmark cases.

Inspect OpenFE overlap/mixing, equilibration, repeat convergence and between-repeat differences before accuracy metrics. Small within-repeat MBAR errors can coexist with systematic/repeat disagreement. A completed job is not proof of reliable estimation; documented diagnostic thresholds are heuristics, not universal physical guarantees.

Benchmark matched experimental transformations or nodes without fitting an arbitrary offset on the test set. Separate assay measurement uncertainty, simulation statistical uncertainty and protocol/systematic error. Use paired errors, RMSE/MAE with interval estimates and rank/calibration summaries appropriate to sample size. Bootstrap independent ligands/chemical series or targets rather than correlated edges; record training/tuning/holdout roles and series leakage. Keep failures/coverage in the denominator and do not silently drop difficult compounds.

Return matched identities/assays, exclusions and censoring, signed graph and covariance, simulation health, per-case predictions/errors, uncertainty, coverage and sensitivity to assay choices. The provided network/Kd control validates arithmetic; no native OpenFE simulation or measured benchmark accuracy was performed.

Read [public source metadata](../../../../citations/by-skill/experiment-matched-free-energy-benchmarking.md) for the exact local passages and limits.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/experiment-matched-free-energy-benchmarking.md)
