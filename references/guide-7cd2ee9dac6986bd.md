<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located decisions

Paraphrased adaptations for the named skill. Only the listed source passages were inspected; no universal thresholds or reproduced engine performance are claimed.

## sc-p1

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Using a predicted pocket, interface or variant site as structural evidence

**Action:** Inspect confidence of the actual region and relative domain placement; preserve uncertain segments and check any experimental constraints. Treat even high local confidence as fallible.

**Assumptions:** Confidence is paired to the exact coordinate sample with native axes/units.

**Diagnostic:** Report region coverage/confidence, domain-orientation uncertainty and apo/holo/construct context.

**Failure:** A whole-chain mean masks an uncertain pocket or interdomain orientation; high confidence is treated as experimental confirmation.

**Interpretation limit:** The paper pocket cohorts and pLDDT90 partition are study-specific, not universal cutoffs or transferable cross-model calibration.

## sc-p2

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Comparing predictors or reporting candidate success after sampling

**Action:** Separate the model-ranked candidate from an oracle selected using experimental reference RMSD. Match target task, sample budget, alignment/mask and evaluation definition before comparing scores.

**Assumptions:** The reference, native label-chain mapping and candidate inventory are fixed independently of model selection.

**Diagnostic:** Record ranked-result and best-of-samples reference metrics separately, with failed/unassessable cases and exact evaluated region.

**Failure:** Reference RMSD chooses the delivered candidate while its result is labeled deployable ranking performance.

**Interpretation limit:** FoldBench rankings and LRMSD/LDDT-PLI thresholds describe its dated versions/tasks; they are not universal ligand correctness or affinity rules.

## sc-p3

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Applying a published predictor comparison to a new release or novelty regime

**Action:** Retain checkpoint/commit, search/template provenance, cutoff and protein-plus-ligand similarity definitions; interpret the corresponding task/subset rather than an aggregate winner.

**Assumptions:** Training/cutoff provenance may be incomplete and must stay explicit.

**Diagnostic:** Separate unseen-protein from unseen-ligand conditions; store benchmark target filtering, sampling and assessable counts.

**Failure:** A date-only holdout is assumed chemically independent, or an old benchmark rank is assigned to a newer model.

**Interpretation limit:** The source compares named releases; its filters are reproducibility details rather than eligibility rules for every biological task.

