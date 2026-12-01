---
name: progen2-model-basics
description: "Use ProGen2 with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ProGen2 with its checkpoint contract

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Autoregressive transformer decoder trained to predict the next amino-acid token. Standard checkpoints use UniRef90 and BFD30. BFD90 and OAS variants use different corpus mixtures or antibody data as described in the paper. [Primary documentation](https://github.com/salesforce/progen/tree/main/progen2).

1. Pin model size, corpus variant and tokenizer.
2. Account for next-token label shifts, end tokens and sequence length when computing likelihood. The official `likelihood.py` removes the final terminal target, restricts/renormalizes the scoring logits to amino-acid token IDs 5–29, and averages forward and reversed log scores. This is distinct from a raw full-vocabulary forward likelihood including stop probability; record both the vocabulary normalization and direction ensemble.
3. Record sampling parameters and any prefix conditions with generated candidates.

## Model details

Read [the checkpoint reference](../../../../references/guide-6913623c95ed9955.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

The primary repository, ProGen2 subdirectory guide and original paper were archived; native inference is pending. Total and length-normalized likelihood rank variable-length sequences differently. Their biological meaning requires endpoint-specific evidence.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/progen2-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

Apply causal label shifts and distinguish summed from per-residue likelihood for variable lengths. Return checkpoint/corpus, prefix and sampling settings, generated sequence or score, stop-token handling and length normalization. Sampling a probable sequence supplies a proposal, not a calibrated endpoint or functional protein.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/progen2-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/progen2-model-basics.md)
