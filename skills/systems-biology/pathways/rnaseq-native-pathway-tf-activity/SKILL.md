---
name: rnaseq-native-pathway-tf-activity
description: "Infer native pathway/TF footprint scores from replicated expression with resource coverage, precision checks and separate donor-condition testing."
---

# Native pathway and TF activity

Use for prior-informed functional interpretation of bulk or pseudobulk expression. Pathway-member enrichment, perturbation-responsive footprints, TF abundance and directly measured protein activity are different endpoints. Scores support hypotheses while orthogonal validation is absent.

Require organism, gene namespace, sample/donor identities, count or expression state, independent design/contrast and resource provenance. Reuse suitable verified counts/results rather than restarting FASTQ processing. Preserve the measured gene universe; missing targets are unavailable evidence, not proof of inactivity.

Pin the resource/version, source/sign/weight meanings, organism mapping and tool API. PROGENy supplies perturbation-derived footprints. CollecTRI combines signed regulatory evidence with source-specific rights; do not assume a blanket license or expand protein complexes without a declared mapping. Drop ambiguous sign edges under a documented rule and preserve exclusions. Conflicting duplicate weights require review.

Declare resource selection and target-support policies before intersecting measured genes. A ranked pathway target list or a predeclared TF subset changes coverage; neither a chosen subset nor a minimum measured-target count is a universal accuracy threshold. Export resource/observed-target counts, exact selected edges and exclusions.

Preserve original count provenance, keyed sample order and the exact transformed expression matrix. A declared regularized logCPM representation is not automatically TMM normalization. If across-gene centering is used for numerical conditioning, inspect the model's intercept and invariance assumptions instead of treating preprocessing names as interchangeable.

For decoupler1.8.0 ULM, inspect aligned weights/expression, zero weights for unlinked measured genes, numerical precision and the actual gene-regression t-statistic definition. Gene-fit p-values are not donor-condition p-values. Validate precision-sensitive scores/tails before selecting a tolerance; independent donor-level inference requires its own design and contrast. A double-precision reference and native float32 accumulation can differ without establishing biological accuracy.

For condition comparisons, convert stored native scores to float64 BEFORE paired differences, means and null calculations. Eight pairs give256 exact sign patterns. Include the observed and mirrored arrangements; a nonzero two-sided exact test cannot have p<2/256 in this setup. Adjust across the prespecified tested regulator family, and state exchangeability/sampling assumptions. More cells do not add donors.

This qualifies native mechanics on one processed experimental case, not pathway causality, drug response, target engagement or experimental protein activity.

Read [public source metadata](../../../../citations/by-skill/rnaseq-native-pathway-tf-activity.md) and the [portable execution skill](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/transcriptomics/execute-rnaseq-native-pathway-tf-activity/SKILL.md) when running the method.

## Practical result and retained limits

Preserve score-input precision and cast to float64 before differences, means and null calculations. Keep ULM gene-fit statistics distinct from donor-condition inference and measured protein activity. For an exact paired sign-flip test, enumerate all2^n declared sign patterns including observed/mirrored states under the stated two-sided statistic; report its discrete p-value resolution and retain ties. An altered comparison does not refit upstream ULM or validate high-precision tails; independently check numerical formulas, variance and BH scope.

## Regulatory-sign provenance

CollecTRI signs can be inferred from literature prevalence or other edges in a regulon; its published procedure also assigns activating signs when no mode-of-regulation evidence is available. Preserve the sign source and any default/imputed status when available. A positive stored edge is not necessarily a directly measured activating interaction in the requested condition.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rnaseq-native-pathway-tf-activity.md)
