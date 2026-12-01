<!-- Authored procedural guidance; cited sources retain their own rights. -->

# CARP reference

## Architecture and objective

Dilated ByteNet convolutional encoder trained by masked protein sequence reconstruction.

## Training sources

The upstream sequence-models repository identifies the March 2020 UniRef50 release.

## Checkpoint parameters

The repository lists small models through carp_640M, with separate MIF and MIF-ST structure-aware models.

## Inputs and applications

Sequence batches prepared by the model-specific collater and residue vocabulary. Per-residue features and sequence-model likelihood features.

## Limits and current evidence

CARP, MIF and MIF-ST use distinct input and training contracts despite sharing a repository. Public repository and model API documentation were collected; native validation is pending.

[Primary project](https://github.com/microsoft/protein-sequence-models).
