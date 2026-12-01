---
name: msa-transformer-model-basics
description: "Use MSA Transformer with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use MSA Transformer with its checkpoint contract

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

Transformer with axial attention across aligned residues and sequence rows. The original release uses protein multiple-sequence alignments associated with UniRef50 families. [Primary documentation](https://github.com/facebookresearch/esm).

1. Validate query identity, aligned row lengths and A3M insertion handling.
2. Pin row subsampling, order and effective diversity with the checkpoint.
3. Mask and extract the intended query row while preserving gap-column mapping.

## Model details

Read [the checkpoint reference](../../../../references/guide-b607b5eece7f472d.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Primary Meta repository and original MSA Transformer paper were archived; native inference is pending. Alignment depth, redundancy and preprocessing affect the model input and must be retained in comparisons.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/msa-transformer-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

Use a shared alignment-column coordinate system and preserve the query-row gap-to-residue map. The standard ESM-MSA-1b checkpoint is distinct from ESM-2; aligned depth, row sampling/order and redundancy are part of input identity. Return the query/alignment digest, A3M insertion transformation, retained rows and column map, checkpoint and extraction/scoring definition. Alignment-conditioned features do not inherit single-sequence validation merely through a common API.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/msa-transformer-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

## Version and backend boundary

The original fair-esm repository is archived and now resolves to Biohub/esm-archive. Retain this checkpoint family and its historical results, but pin that legacy backend explicitly: the newer Biohub esm SDK shares an import name and is not a drop-in loader for every legacy model. Bind package/module, alphabet and trusted checkpoint format before reusing outputs. [Official legacy repository](https://github.com/facebookresearch/esm).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/msa-transformer-model-basics.md)
