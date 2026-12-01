---
name: esm-if1-model-basics
description: "Use ESM-IF1 with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ESM-IF1 with its checkpoint contract

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

Geometric vector-perceptron encoder with an autoregressive transformer decoder for inverse folding. The released model combines experimental structure data with approximately 12M AlphaFold2-predicted structures as described in the original paper. [Primary documentation](https://github.com/facebookresearch/esm).

1. Verify atom ordering, chain context and masked/missing coordinates.
2. Use the checkpoint-specific coordinate converter and decoder.
3. Record sampling temperature and distinguish conditional likelihood from native sequence recovery. The native scoring utility returns separate per-residue means over all sequence targets and over targets with finite backbone coordinates. Preserve which positions and denominator define the requested score, and leave the coordinate-filtered mean undefined when that eligible set is empty.

## Model details

Read [the checkpoint reference](../../../../references/guide-3a88748822f3a2ff.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Primary repository and original inverse-folding paper were archived; ESM-IF1 execution is pending. Sequence output requires an independent assessment of the proposed fold and any intended function.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/esm-if1-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

The released esm_if1_gvp4_t16_142M_UR50 checkpoint is approximately 142M parameters. Its conditioning uses backbone N/CA/C coordinates, missing-atom masks and chain context with an optional target sequence. Pin the coordinate converter/decoder and atom order rather than feeding a generic coordinate array. Return the residue/chain/atom mapping, masked positions, checkpoint, temperature and conditional score or sequence output; sequence recovery and likelihood remain separate from fold/function evidence.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/esm-if1-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

## Version and backend boundary

The original fair-esm repository is archived and now resolves to Biohub/esm-archive. Retain this checkpoint family and its historical results, but pin that legacy backend explicitly: the newer Biohub esm SDK shares an import name and is not a drop-in loader for every legacy model. Bind package/module, alphabet and trusted checkpoint format before reusing outputs. [Official legacy repository](https://github.com/facebookresearch/esm).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esm-if1-model-basics.md)
