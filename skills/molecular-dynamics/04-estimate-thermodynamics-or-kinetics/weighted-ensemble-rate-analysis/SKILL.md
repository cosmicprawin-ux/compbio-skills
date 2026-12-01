---
name: weighted-ensemble-rate-analysis
description: "Analyze WESTPA weighted-ensemble kinetics using conserved weights, lineage, source-sink flux, physical time and replicate uncertainty."
---

Use for WESTPA weighted trajectory output, especially rare-event flux and rate inference. Require iteration tau with physical units, segment weights and parent lineage, state definitions, initial/source distribution, source-sink recycling rules, and independent run identifiers.

Validate probability conservation across splitting and merging before analysis. Daughter trajectories inherit probability whose sum equals the parent's; merged representatives carry the combined probability. Daughter counts are not independent equal-weight events. Bin definitions guide sampling; they do not by themselves define the physical metastable states.

Assign macrostates and history/color information consistently, preserving the assignment version. Use weighted target crossings with the estimator's native iteration normalization. WESTPA analysis quantities reported per iteration require division by physical tau; do not divide a physical-time rate twice. Distinguish native conditional_fluxes, which are not divided by initial macrostate population, from population-normalized state-to-state rates. In a stationary recycling ensemble with total probability normalized to one, the sink flux per physical time equals 1/MFPT under the declared source/recycling distribution. A history-conditioned state-to-state rate uses its corresponding source/color population normalization; do not interchange these quantities or treat transient flux as equilibrium kinetics.

Check initial relaxation, cumulative and block flux, recycling transients, state boundary sensitivity, parent-child history and independent repeats. Estimate uncertainty with lineage/time correlations respected; bootstrapping cloned endpoints independently gives artificial confidence. A single successful crossing does not establish a converged rate. No crossings mean an unobserved rare event, not a measured zero rate.

For association, explicitly record concentration/standard-state and encounter-volume assumptions. k_on carries concentration^-1 time^-1 and k_off time^-1; converting pseudo-first-order rates requires a justified concentration. Do not infer k_on from an arbitrary box without the appropriate method correction.

Return weighted flux/rate with tau, state/source definitions, estimator and burn-in, uncertainty, effective event information, convergence/sensitivity plots and unresolved dependencies. Use WESTPA native analysis for real data; the provided weighted-flux toy control does not execute WESTPA or validate molecular kinetics.

Read [public source metadata](../../../../citations/by-skill/weighted-ensemble-rate-analysis.md) for the exact local passages and limits.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/weighted-ensemble-rate-analysis.md)
