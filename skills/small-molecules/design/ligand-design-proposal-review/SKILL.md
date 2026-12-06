---
name: ligand-design-proposal-review
description: "Review generated or structure-guided small-molecule design proposals using chemical-state, conditioning, 3D validity, novelty, leakage and multiobjective evidence; keep candidates distinct from demonstrated binders."
---

# Review a small-molecule design proposal

Use this for choosing or reviewing candidate chemistry, a generative-design evaluation, or a structure-guided proposal. Return the supported decision and the next evidence needed. It does not implement or run a generative model. Protein design around a fixed ligand is a separate task.

Read [evaluation decisions](../../../../references/guide-0c06f6c824c52c99.md) for benchmark semantics, 3D comparisons, and multiobjective selection. For incoming generated files, apply the companion `generated-ligand-artifact-intake` contract or an equivalent inspectable manifest before interpreting scores.

## Bind the design question

Record target/construct and biological state, desired endpoint and assay context, allowed chemical forms, fixed scaffold/fragments/pharmacophore or pocket constraints, and the available evidence. Distinguish unconditional graph generation, ligand-guided optimization, pocket-conditioned generation, docking of existing chemistry, and protein generation conditioned on a ligand.

Match the actual released method/checkpoint and supported input mode; a model name does not establish a capability.

Pin chemical graph, isotopes, charge, defined/undefined stereochemistry and state-selection policy. Preserve source and standardized structures separately. Record receptor chains/residues, cofactors/metals/waters, pocket selection, units and coordinate transforms; retain the conditioning ligand's provenance and whether it supplies the pocket location or other test information.

A pocket extracted around a known ligand is an information condition to declare, not evidence that a method located a site blindly.

## Evaluate chemistry and coordinates before selection

Keep every generation attempt, raw output, reconstruction failure, invalid/disconnected structure and filtering decision. Separate exact-state identity from normalized chemical checks. Assign graph-state IDs distinct from conformer/pose IDs; different atom orders or poses do not establish novel molecules.

Evaluate parsability/sanitization and actual coordinate-derived stereochemistry, finite 3D geometry, ring/planarity and strain diagnostics, receptor/cofactor clashes, and constraint satisfaction separately. Record versions/configurations and unsupported chemistry. A force-field or heuristic failure needs inspection; it does not by itself prove the compound cannot exist.

Successful sanitization and PB-validity do not establish synthesis, biological affinity or an exact bound microstate.

When graph identity and a defensible reference exist, compare poses after a receptor-derived alignment with a chemically approved bijective mapping and allowed stereochemistry-preserving symmetry alternatives. Never ligand-fit away the pocket displacement.

For genuinely new graphs, reference ligand RMSD is not defined as a same-ligand pose metric; use declared scaffold/fragment correspondence or contact/constraint diagnostics with their own labels. Keep generated, relaxed and redocked coordinates and ranks distinct.

## Evaluate the proposal set

Freeze cohort, eligible labels and fitting/calibration/selection/assessment roles before using outcomes. Audit ligand exact/state duplicates, chemical series/scaffolds, related proteins/pockets, temporal overlap and training/reference provenance. Report known overlap and unknown training sets explicitly; a named split does not establish independence.

If tuning used test labels or a selection oracle, treat those outcomes as development evidence and obtain a protected assessment for a generalization claim.

Report attempted, reconstructed, valid, unique-state, 3D-eligible and selected counts and reasons, with each metric's denominator. Compare novelty against a named dated reference under pinned identity policy; also report nearest-neighbor similarity and scaffold/series diversity with fixed settings. Novelty to a training list is neither absence from all literature nor patent novelty.

Diversity across poses is not chemical diversity. A high novelty fraction can coexist with invalid chemistry or poor usefulness.

Compare against appropriate matched starting compounds, retrieval/nearest-neighbor or enumeration baselines, and the unoptimized generator where useful, using matched inputs, oracle/search budgets, filters and evaluation populations. Keep distribution-matching benchmarks separate from goal-directed optimization and 3D pocket evaluation.

State seed/target/series units and failures rather than treating correlated poses as independent replicates.

Predeclare hard constraints and objective directions/units, then show potency proxy, selectivity evidence, ADMET, physicochemical balance, uncertainty/domain and synthesis feasibility together. Distinguish measured endpoints from learned scores, docking scores, QED/SA heuristics and route proposals. Show Pareto trade-offs and missing objectives; disclose transformations/weights and sensitivity if scalarizing.

Do not repeatedly optimize and assess against the same model as if the latter were independent validation. Predicted gains outside domain or smaller than their uncertainty remain uncertain.

## Return a bounded decision

Return `REVISE INPUT`, `REJECT FOR STATED CONSTRAINT`, `HOLD FOR EVIDENCE`, or `PRIORITIZE FOR NEXT TEST`, with candidate identities, pass/fail/unknown evidence, trade-offs, comparison population, excluded/failure counts, and a falsifiable next test. These candidate-level labels are not project-direction GO verdicts.

A research-direction recommendation additionally requires its applicable prior-art and post-filter data-sufficiency vetting.

Prioritization is a proposal for the specified next test. Generated poses, favorable score/rank, novelty, and native tool success are not experimentally supported affinity, selectivity, synthesis, or drug activity. Do not fabricate measured values or call a generated molecule a confirmed binder. Keep missing data visible.

Qualification: source-grounded local workflow with bounded hypothetical decision cases; no model execution, native chemical validation, agent-accuracy measurement or prospective discovery result.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-design-proposal-review.md)
