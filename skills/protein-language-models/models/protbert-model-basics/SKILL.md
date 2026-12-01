---
name: protbert-model-basics
description: "Use ProtBERT with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ProtBERT with its checkpoint contract

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Bidirectional BERT transformer with masked amino-acid prediction and no next-sentence pretraining objective. The Rostlab/prot_bert card identifies UniRef100 training. The prot_bert_bfd card describes a separate BFD checkpoint. [Primary documentation](https://huggingface.co/Rostlab/prot_bert).

1. Pin the UniRef100 or BFD checkpoint and tokenizer together.
2. Preserve the rare-residue conversion policy and verify special-token offsets.
3. Separate pretraining context length from operational truncation and pooling choices.

## Model details

Read [the checkpoint reference](../../../../references/guide-23ba6d03802caddd.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Public model cards and ProtTrans documentation were collected; new runtime validation is pending. ProtBERT and ProteinBERT are independently developed models with different architectures and training targets.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/protbert-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

For the named ProtBERT release use uppercase, space-separated residues with the documented rare-residue normalization and BERT special-token positions. Pin UniRef100 versus BFD checkpoint/tokenizer together and read exact vocabulary/position/layer widths from that config. Return original/normalized sequence mapping, tokenizer offsets, model/layer/pooling and residue or pooled output shape. Training context length, a runtime truncation policy and a window aggregation policy are separate facts.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/protbert-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protbert-model-basics.md)
