<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Metric and ensemble definitions

Match each member to the same independent observation key and label. State the missing-member policy before averaging. A mean over predictions followed by RMSE differs from the mean of per-member RMSE values.

For N matched observations, RMSE is sqrt(mean((prediction−label)^2)) and MAE is mean(abs(prediction−label)). A global Pearson coefficient differs from an average or median of per-protein coefficients. Record the observation counts and proteins contributing to each aggregate.

Handle constant-label or constant-prediction groups explicitly when computing correlations. Keep excluded groups and their reasons. Use protein/group resampling when that is the independent sampling unit. Variation among seeds does not automatically calibrate predictive or assay uncertainty.

An ensemble-mean prediction metric and a separately stored test metric can have different denominators/definitions. Preserve both field identities and source aggregation rules instead of choosing the favorable value or assuming equivalence.

For a new performance comparison, use matched datasets, units and evaluation roles and inspect leakage with the existing benchmark split audit. A replay of recorded predictions supports reproducibility of that table's arithmetic.
