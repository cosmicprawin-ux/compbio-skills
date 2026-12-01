---
name: esm1v-model-basics
description: "Use ESM-1v with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ESM-1v with its checkpoint contract

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

Bidirectional masked sequence transformer using the ESM-1b-style model architecture. The public release describes UniRef90 pretraining for zero-shot variant effect scoring. [Primary documentation](https://github.com/facebookresearch/esm).

1. Pin each ensemble member and the exact scoring strategy.
2. Validate WT identity and sequence offsets for each mutation.
3. Aggregate matched scores and retain per-member variation. To reproduce the published multi-mutant Eq.1, mask all mutated sites in the same input and sum their mutant-versus-WT log odds under that context. Individually masked WT-context sums are a distinct approximation. Both sums require their conditioning definition and do not become a joint sequence likelihood.

## Model details

Read [the checkpoint reference](../../../../references/guide-1b4a499e33b4def7.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Primary repository and original variant-scoring paper were archived; native ESM-1v ensemble scoring is pending. A model ensemble does not independently calibrate scores to experimental units or remove pretraining overlap.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/esm1v-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

The ESM-1v reference describes five independently initialized 650M checkpoints. Bind each member to the same WT sequence, mutation positions/offsets, masking strategy and score normalization before aggregating. Keep member scores and variation; an average over mismatched mutation contexts is invalid. Return per-member WT-relative dimensionless scores, aggregation rule, WT checks and explicit endpoint interpretation. Ensemble spread is not an experimental-unit calibration or proof against pretraining exposure.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/esm1v-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

## Version and backend boundary

The original fair-esm repository is archived and now resolves to Biohub/esm-archive. Retain this checkpoint family and its historical results, but pin that legacy backend explicitly: the newer Biohub esm SDK shares an import name and is not a drop-in loader for every legacy model. Bind package/module, alphabet and trusted checkpoint format before reusing outputs. [Official legacy repository](https://github.com/facebookresearch/esm).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esm1v-model-basics.md)
