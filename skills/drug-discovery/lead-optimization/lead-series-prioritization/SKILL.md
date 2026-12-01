---
name: lead-series-prioritization
description: "Integrate potency, selectivity, ADMET and SAR evidence to prioritize a small-molecule lead series for the next research decision, preserving missingness, assay context and uncertainty."
---

# Prioritize a lead series from integrated evidence

Use for an existing series and a stated next decision: select compounds to measure, make, or retain. This is a research prioritization workflow; it does not establish clinical safety or nominate a development candidate. Read [public source metadata](../../../../citations/by-skill/lead-series-prioritization.md) for exact source passages and adaptation limits.

Define the decision contract first: intended research use, on-target and relevant off-targets, molecular format/state, required endpoints, objective directions or desired ranges, hard constraints with their rationale, batch size and feasible synthesis/assay resources. Distinguish a requirement from a preference. If objectives are missing, give an evidence inventory and conditional comparisons while identifying the missing choice; do not invent a universal utility function.

Build or inspect a compound-by-endpoint evidence table. Keep exact chemical state and parent/salt/stereoisomer mapping, compound/sample IDs, assay/source IDs, target species/construct, endpoint, relation, units, conditions, replicate lineage and experimental versus predicted provenance. Preserve raw records and exclusions. For structured intake, use the companion `compound-priority-table-intake`; its accepted table is a traceable handoff, not scientific certification.

Assess support before combining evidence:

- Compare potency/SAR within compatible endpoint and assay context. IC50, Ki, Kd and cellular response remain distinct even when represented on a common logarithmic scale. Retain conflicting replicates and censored bounds. A substitution effect from one pair is local evidence, not a transferable rule; count independent compound pairs separately from fragmentations.
- Keep selectivity panels sparse. Unknown targets remain unknown; compute ratios only when reviewed comparability and orientation support them. Preserve strict bounds. A structural alert calls for assay-specific follow-up; a pattern match alone does not establish interference.
- Keep solubility, permeability, clearance, binding and toxicity separate. Model/version, applicability domain, uncertainty type and calibration/evaluation population accompany predictions. Nominal intervals and similarity scores do not create an individual probability of success. A narrow interval under chemistry shift can still be unreliable.

Read the relevant canonical specialist skill through [references/reuse.md](../../../../references/guide-f57b88877f4adc67.md) when that question controls the decision; do not rerun every endpoint workflow for a simple table review.

Compare only declared, compatible objectives. For complete point estimates, A dominates B if A is no worse on every objective and strictly better on at least one, after declared directions/transforms. Pareto membership depends on the candidate set and included objectives; it neither orders all trade-offs nor establishes quality. Keep incomplete compounds in a visible unresolved queue rather than imputing favorable values or penalizing missingness silently. Report partial comparisons with their exact endpoint subset; do not call them a complete Pareto ranking. When uncertainty/bounds permit different orderings, show that ambiguity and the measurement that would resolve it. Separate structural feasibility and assay validity from numerical attractiveness.

A user-approved weighted/desirability score may help choose among trade-offs. Record transformations, normalization reference, weights, target ranges and missing-data policy. Inspect whether rankings change under plausible preferences/uncertainty; correlated endpoints can count the same evidence twice. Do not reuse a project-specific score as a universal medicinal-chemistry rule. The source Pareto study optimized docking oracles; recovering their front is not measured biological selectivity or ADMET validation.

Return a decision table with compound/state, evidence support, objective trade-offs, constraint status, uncertainty/missingness, provisional action, decisive source IDs and rationale. Separate supported priorities, evidence-limited alternatives and exclusions with reasons. Include a small next-test queue ordered by which result would change the decision, with cost/feasibility when supplied. Preserve useful partial answers when one ranking claim is unsupported. Do not initiate experiments, synthesis or compute beyond the user's authorization.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/lead-series-prioritization.md)
