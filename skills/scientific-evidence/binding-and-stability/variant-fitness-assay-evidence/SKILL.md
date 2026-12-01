---
name: variant-fitness-assay-evidence
description: "Interpret MAVE and ProteinGym fitness labels and select benchmark evidence without equating functional scores to thermodynamic or clinical outcomes."
---

# Variant fitness assay evidence

Use MaveDB to trace an experimental score set to its experiment, target sequence, score definition and processing metadata. Use ProteinGym when the task is benchmark selection or comparison; it combines heterogeneous assay categories and benchmark settings rather than defining one physical quantity.

Read selection type, biological system, score direction, normalization, reference variants, replicate processing, uncertainty/censoring and variant encoding. Preserve assay category (activity, binding, expression, organismal fitness, stability) and sequence background. A fitness, enrichment, expression or abundance score is not automatically folding or binding ΔΔG. An experimental assay is not a clinical pathogenicity verdict; keep expert clinical annotation datasets and functional assays separate.

Check whether benchmark direction normalization changes the raw score and retain both. For zero-shot models, document pretrained model and sequence/structure exposure; for supervised evaluation, respect split design and family/study overlap. MaveDB score sets reused by ProteinGym are shared source data, not independent validation. Use per-assay/family metrics with stated aggregation rather than pooling incompatible numeric scores. Report the frozen benchmark version; the online leaderboard is time-dependent and does not certify a model for a new task.

Read [public source metadata](../../../../citations/by-skill/variant-fitness-assay-evidence.md) when selecting a source or checking a database-specific assertion. Use the linked bibliographic records to locate the original source and inspect the passages supporting a database-specific assertion. Apply endpoint, condition, pairing and evidence-type checks to the caller's actual records. Report which source passages and checks were available; source association alone does not establish claim verification or live database availability.

## Applying the evidence to the requested task

Pin the exact ProteinGym release and served-paper hash; the archived 49-page PDF and its indexed abstract differ numerically. Do not mix counts or curation across versions. Separate zero-shot target-label access from pretraining/homolog/MSA/structure exposure and supervised fitting.

For that served version, supervised substitution Contiguous/Modulo use observed mutated positions and single substitutions; supervised indels use Random. Random mutant folds do not establish unseen-position/family performance. Bind assay/reference, full mutation set, offsets/ranges and reconstructed mutant sequence before scoring; reject WT mismatches and unsupported scorer types. Fixed-position masked-marginal substitution scores are not indel scores.

Preserve per-assay metrics and aggregation weights: the paper's corrected average weights function groups equally after within-group averaging. Its stability subset was selected partly using evolutionary-model correlation; the historical 0.2 filter is not a universal quality cutoff or independent validation.

Evaluate functional-assay and clinical-label performance separately, retaining circularity/overlap and method objectives. When assays/predictors disagree, inspect readout and residue context (accessibility, disorder and functional annotation), keeping discordance explicit rather than automatically relabeling one source. Task-specific optimization also matters; do not attribute every clinical ranking difference solely to leakage.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/variant-fitness-assay-evidence.md)
