---
name: poet-model-basics
description: "Use PoET with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use PoET with its checkpoint contract

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Hierarchical autoregressive sequence-of-sequences transformer with a sequence-order-independent positional encoding. The original paper forms per-query DIAMOND homology sets from UniRef50 and resamples their members through UniRef100; these sets can overlap and are not disjoint independence groups. Its causal model shows small nonzero ordering effects in AppendixB, so preserve prompt order and do not assume exact score permutation invariance. [Primary documentation](https://github.com/OpenProteinAI/PoET).

1. Record family retrieval, filtering, prompt sampling and context limits.
2. Verify target and context identity handling and use the documented sequence-order convention.
3. Check score normalization and prompt ensembles against a matched WT.

## Model details

Read [the checkpoint reference](../../../../references/guide-341e1045085c9a9c.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Original inference documentation requires a GPU runtime. The source-code MIT license and model-weight license are separate.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/poet-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

Original PoET accepts protein-family context and target sequences, with documented A3M-derived context workflows. Preserve retrieval/filter database, sampled prompt members and order convention, context budget and target/WT comparison. Return context and target identities, checkpoint, prompt ensemble and raw versus normalized/WT-relative score. Resolve original PoET separately from PoET-2. The archived inference instructions require GPU resources, while code MIT terms and weight terms remain separate; source inspection does not authorize either download or execution.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/poet-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/poet-model-basics.md)
