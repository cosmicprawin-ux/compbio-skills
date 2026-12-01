<!-- Authored procedural guidance; cited sources retain their own rights. -->

# ESM C reference

## Architecture and objective

Sequence transformer trained by masked amino-acid prediction for representation learning.

## Training sources

Natural-protein sequence collections are described in the ESM C release and associated paper. The downloaded model card does not enumerate every constituent dataset release, so checkpoint-specific corpus provenance remains attached to the release source.

## Checkpoint parameters

300M, 600M and 6B scales are described upstream. The checked 600M configuration has 36 layers, width 1152 and 18 attention heads.

## Inputs and applications

Amino-acid sequence tokens plus the matching attention and special-token masks. Per-residue embeddings, protein-level features and task-head adaptation.

## Limits and current evidence

An ESMC package name or an asset folder is insufficient to establish loader compatibility. Its sequence representations need separate evaluation for a chosen biological endpoint.

[Primary project](https://github.com/evolutionaryscale/esm).
