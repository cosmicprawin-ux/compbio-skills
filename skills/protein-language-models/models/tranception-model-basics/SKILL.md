---
name: tranception-model-basics
description: "Use Tranception with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use Tranception with its checkpoint contract

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Autoregressive transformer with specialized attention/local processing and optional inference-time retrieval from homolog alignments. The paper describes UniRef100-derived pretraining, with about 249M training sequences after preprocessing. Retrieved alignments are separate inference inputs. [Primary documentation](https://github.com/OATML-Markslab/Tranception).

1. Verify MSA query mapping, sequence weighting and variant position conventions.
2. Declare retrieval-enabled state and its weight. The original method combines autoregressive and retrieval log scores, equivalent to a geometric combination in probability space up to normalization; it is not an arithmetic probability mixture.
3. Keep alignment realignment and scoring windows explicit for indels. The original method uses autoregressive scoring alone at inserted or entirely uncovered MSA positions; do not fabricate empirical homolog support there.

## Model details

Read [the checkpoint reference](../../../../references/guide-c4f038016761823d.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Official code and original paper were collected; retrieval scoring is pending.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/tranception-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

Keep the query/variant sequence and optional retrieved homolog MSA as separate identities, with query-column mapping, weights, realignment, scoring windows and retrieval-enabled state. Small/medium/large checkpoint contexts and compute needs are distinct. Return checkpoint and retrieval/database/prompt identity plus substitutions/indels and the exact likelihood-ratio/normalization definition. Source-described UniRef100 pretraining does not include a claim that current retrieved alignments are unchanged or were absent from benchmark exposure.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/tranception-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/tranception-model-basics.md)
