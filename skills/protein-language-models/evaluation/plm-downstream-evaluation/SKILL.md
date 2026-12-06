---
name: plm-downstream-evaluation
description: "Audit or evaluate frozen protein embeddings, supervised heads and retrieval using residue-aligned inputs and split/calibration contracts matched to the declared deployment claim."
---

Declare the task observation, label/units, assay/condition, independent sampling unit and intended deployment/generalization before choosing split gates. A protein or variant phenotype is one task observation per eligible protein/variant/condition; never broadcast it to residues and count them as independent labels.

Verify the feature-to-label join using sequence identity plus chain/canonical residue keys where relevant, retained ranges and an explicit token-to-residue map. Equal row counts do not prove alignment. Exclude padding and every special token using the model-specific mapping: an attention mask can include BOS/EOS. Select eligible rows before reducing; reject empty masks or nonfinite selected residues.

Excluded NaN/Inf must not poison pooling. Record checkpoint/tokenizer/layer, transformations and cache identity; see [input checks](../../../../references/guide-abf42839809e3f92.md).

Write an explicit split contract from the declared claim, following [task and independence gates](../../../../references/guide-4e8bb9a38a5e0547.md). Deduplicate exact task examples and prevent shared replicate/independent-observation leakage across assessment roles. Preserve incompatible conditions and provenance rather than averaging them.

Parent, family or exact-sequence disjointness is required when it defines the claimed generalization or sampling independence; it is not a universal rule. Within-parent variant or within-family tasks can intentionally share those groups if the relevant task observations and independent units are separated, dependencies are handled, and the claim remains within that population.

Require provenance only for the gates used; missing required fields remain unknown and cannot pass.

For claimed homology separation, additionally declare sequence/domain representation, alignment method, identity denominator, gap/coverage policy, threshold and equality convention. Audit retained cross-role pairs, maximum identity per sequence, evaluated pair coverage and violations. Recount fold/class retention after enforcement.

Group strings only test bookkeeping; incomplete pair checks leave uncertainty and no threshold proves pretraining exclusion. [GraphPart decisions](../../../../references/guide-c0e2188bc25f3957.md) apply to this homology-separation claim.

Fit preprocessing within each allowed model-fit split; tune on eligible validation with the dependence structure respected. Compare matched observations with length/composition/alignment or simple-feature baselines and a fixed linear head before increasing complexity. Calibration is optional unless requested or claimed. Protect final assessment predictions from model selection and calibration fitting.

Read [calibration alternatives](../../../../references/guide-70ba834dbc7b05ed.md) only when probability calibration is in scope.

Report regression error in declared units alongside a declared correlation convention: perfect correlation can coexist with severe bias. For classification, declare classes, threshold selection and imbalance; an undefined metric is not zero.

Freeze retrieval positives and legitimate query/gallery population; exclude self/duplicate task matches that trivialize the task, without forbidding homologous positives that the declared retrieval task requires.

Return task/input/split contracts, gate-specific retained/excluded IDs and independent counts, required-provenance unknowns, pair-audit coverage where claimed, endpoint metrics and limitations. Positive scalar temperature preserves class argmax; changed calibration scores alone do not establish biological transfer.

Mechanics checks, deterministic labels and two-protein caches do not establish model benefit.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-downstream-evaluation.md)
