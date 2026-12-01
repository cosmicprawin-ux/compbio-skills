---
name: pathway-transcription-factor-activity
description: "Infer pathway and transcription-factor activity scores from expression with footprint or regulon priors, coverage checks and replicate-aware comparisons."
---

# Pathway transcription factor activity

Read the [public source metadata](../../../../citations/by-skill/pathway-transcription-factor-activity.md). Preserve its qualified scope and non-conflicting checks; the method-specific degeneracy clarification below supersedes a universal zero-sum interpretation.

Declare thresholded ORA, ranked/set scoring or topology mode and its information loss. Preserve measured-gene universe, namespace mapping and annotation version. Inspect overlapping contributing genes before counting significant related pathways as separate mechanisms. Return contributing genes/ranks/effects and overlap-sensitive interpretations; note when transcript-to-gene mapping discards isoform-specific information. [DA-P01](../../../../references/guide-c2fd6294b60de894.md)

Consult [paper decisions and limits](../../../../references/guide-c2fd6294b60de894.md) before interpreting a source result as portable guidance. The new checks are source/controlled-artifact qualification, not a model, simulation, biological or clinical performance benchmark.

## Bounded revision

Choose the scoring endpoint before applying a guard. ORA tests membership enrichment of a selected gene set; a signed perturbation footprint/TF regulon estimates prior-conditioned activity. Preserve the ORA universe/overlap cautions when doing ORA, and the signs, weights and measured-gene background when doing footprint scoring; ORA significance alone does not give signed TF activation.

Apply degeneracy checks to the selected method. A zero signed sum of regulator weights is not a universal invalid-input criterion: balanced positive/negative weights can have nonzero variance and valid ULM scores. The archived decoupler1.8.0 ULM centers weights/readouts and divides by their standard deviations; require a nondegenerate aligned predictor/response and valid residual degrees of freedom, with the declared target-support policy. A denominator-based signed weighted mean needs its own explicit denominator policy. This clarification overrides any inherited zero-sum gate interpreted as applying to every method.

For that native ULM implementation, measured genes without a prior edge receive predictor weight0; an unmeasured target supplies no expression value. Removing the unlinked measured background changes the regression question and must be reported as changed input, not equivalent reuse.

## Regulatory-sign provenance

CollecTRI signs can be inferred from literature prevalence or other edges in a regulon; its published procedure also assigns activating signs when no mode-of-regulation evidence is available. Preserve the sign source and any default/imputed status when available. A positive stored edge is not necessarily a directly measured activating interaction in the requested condition.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pathway-transcription-factor-activity.md)
