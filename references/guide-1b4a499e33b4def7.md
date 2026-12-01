<!-- Authored procedural guidance; cited sources retain their own rights. -->

# ESM-1v reference

## Architecture and objective

Bidirectional masked sequence transformer using the ESM-1b-style model architecture.

## Training sources

The public release describes UniRef90 pretraining for zero-shot variant effect scoring.

## Checkpoint parameters

Five separately initialized 650M checkpoints support ensemble scoring.

## Inputs and applications

WT sequence and explicit residue substitutions with the model alphabet. Masked marginal variant scores and model-ensemble analysis.

## Limits and current evidence

A model ensemble does not independently calibrate scores to experimental units or remove pretraining overlap. Primary repository and original variant-scoring paper were archived; native ESM-1v ensemble scoring is pending.

[Primary project](https://github.com/facebookresearch/esm).
