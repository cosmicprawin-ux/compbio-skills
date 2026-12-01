# Keyed prediction and grouped evaluation

Join predictions and labels by explicit nonblank unique task keys; reject duplicates, missing keys and row permutations. An ensemble across seeds requires identical nonempty key sets and compatible finite labels, with the aggregation rule declared before test evaluation. Seed variation is not independent biological sampling.

Compute RMSE/MAE on matched finite values under one unit/target transformation. Pearson and Spearman require an explicitly handled nonconstant/eligible domain; report undefined cases instead of inventing a coefficient. Keep global and per-protein aggregates distinct and report their denominators.

Validate declared fine/equivalence/group roles and protected test membership without inferring homology from group labels. Leakage and biological generalization need the claim-appropriate independent-unit/sequence checks. No metrics or grouping API is supplied.
