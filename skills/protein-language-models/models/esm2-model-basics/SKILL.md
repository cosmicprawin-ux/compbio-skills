---
name: esm2-model-basics
description: "Use ESM-2 with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ESM-2 with its checkpoint contract

Bidirectional transformer encoder with rotary positional embeddings and masked residue prediction. UR50/D sequence training uses UniRef50-cluster sampling over UniRef90-derived sequence collections. The paper reports about 65 million unique sequences observed during training. [Primary documentation](https://github.com/facebookresearch/esm).

1. Load the exact checkpoint and alphabet together, and record the requested representation layer.
2. Validate the WT residue and map the one-based sequence position past the BOS token before masking.
3. Exclude special and padding tokens from pooled features and retain model-specific likelihood conventions.

## Model details

Read [the checkpoint reference](../../../../references/guide-e552667dd15177e7.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Bind tokenizer offsets, checkpoint, layer and requested output explicitly. ESMFold adds a structure module to sequence representations; an ESM-2 likelihood ratio is dimensionless and requires phenotype-specific evaluation.

Interpret checkpoint dimensions explicitly: the inspected 650M profile uses 33 layers and width 1280; the separate 3B release uses 36 layers and width 2560. Return residue/logit artifacts with the selected layer and actual mask, preserving each scale's evidence.

## Version and backend boundary

The original fair-esm repository is archived and now resolves to Biohub/esm-archive. Retain this checkpoint family and its historical results, but pin that legacy backend explicitly: the newer Biohub esm SDK shares an import name and is not a drop-in loader for every legacy model. Bind package/module, alphabet and trusted checkpoint format before reusing outputs. [Official legacy repository](https://github.com/facebookresearch/esm).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esm2-model-basics.md)
