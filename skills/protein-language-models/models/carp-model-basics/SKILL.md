---
name: carp-model-basics
description: "Use CARP with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use CARP with its checkpoint contract

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

Dilated ByteNet convolutional encoder trained by masked protein sequence reconstruction. The upstream sequence-models repository identifies the March 2020 UniRef50 release. [Primary documentation](https://github.com/microsoft/protein-sequence-models).

1. Resolve the named CARP checkpoint and collater.
2. Check padded lengths, representation layer and logits export separately. In the pinned CARP wrapper, forward returns a dictionary with named `representations` and optional `logits`; retrieve the requested layer explicitly. The layer-zero path in that source stores key `0` at the top level, so inspect the selected implementation before treating every layer as the same schema. An older README tensor-shape example does not establish the wrapper's return type.
3. Use convolutional receptive-field and length behavior when planning sequence windows.

## Model details

Read [the checkpoint reference](../../../../references/guide-cb0bed9c34f079a3.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Public repository and model API documentation were collected; native validation is pending. CARP, MIF and MIF-ST use distinct input and training contracts despite sharing a repository.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/carp-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

CARP uses a dilated ByteNet convolutional encoder and model-specific residue collater; the source reference lists small models through carp_640M. MIF and MIF-ST share the repository but require distinct structure-aware contracts. Preserve padded length, selected representation layer and logits separately, with windows justified by the checkpoint receptive field. Return the resolved checkpoint/collater, normalized input and residue map, extraction or scoring definition and resulting shape; retain documentation-only qualification.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/carp-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/carp-model-basics.md)
