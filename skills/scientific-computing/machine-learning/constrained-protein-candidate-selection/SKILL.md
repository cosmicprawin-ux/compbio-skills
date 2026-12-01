---
name: constrained-protein-candidate-selection
description: "Use when balancing protein activity, stability, expression or other explicitly measured objectives under feasibility and budget constraints."
---

# Select feasible protein candidates across multiple objectives

Define each objective separately: assay meaning, units, desired direction, transformations, measurement uncertainty and missing/censored values. Do not combine expression, enrichment, activity and thermodynamic stability into one unlabeled fitness score. Distinguish hard constraints from preferences, and measured feasibility from predicted feasibility.

Map objective directions explicitly before Pareto calculations. Record a scalarization's weights and scales when used; an unweighted sum of incompatible raw units is not a justified tradeoff. Pareto membership and hypervolume depend on the objective space and reference point. Fix meaningful reference points and transformations before comparing methods; changing them after inspecting results can reverse rankings.

Specify each constraint's sign convention and threshold. In the captured BoTorch tutorial, nonpositive constraint values are feasible; tested native boundary behavior includes zero. An exact numerical boundary is not experimental certainty. Missing feasibility evidence remains unknown, and a prediction near a threshold needs its uncertainty carried into selection.

Compare feasible random, greedy/scalarized and multiobjective strategies under equal budgets and initial data. Report objective-wise observed outcomes, feasible fraction, Pareto set and reference-specific hypervolume with uncertainty across appropriate independent runs. A design that improves one objective may worsen another; avoid presenting a predicted Pareto set as experimentally confirmed.

Report explicit tradeoffs, eligibility and unresolved measurements. Numerical Pareto/hypervolume or constraint checks do not validate a protein acquisition strategy, clinical/manufacturing threshold or an unsupported single best candidate.

## References and qualification

Read [public source metadata](../../../../citations/by-skill/constrained-protein-candidate-selection.md) for the captured versions, source-specific cautions and validation scope. Runtime reproduction belongs in the separate execution package.

## Practical result and retained limits

Return objective-by-objective units/directions and observation status, hard-constraint sign/thresholds, feasible/unknown sets, reference point and candidate tradeoffs. Keep the BoTorch synthetic boundary-zero feasibility check separate from experimental threshold certainty. A supplied measured table may be audited or Pareto-filtered without running an optimizer; leave absent feasibility evidence unknown rather than refusing valid descriptive arithmetic. Published ALDE/UQ studies and standalone BoTorch 0.16 controls do not qualify qNEHVI/qParEGO protein optimization.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/constrained-protein-candidate-selection.md)
