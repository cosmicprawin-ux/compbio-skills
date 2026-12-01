<!-- Authored procedural guidance; cited sources retain their own rights. -->

# MSA Transformer reference

## Architecture and objective

Transformer with axial attention across aligned residues and sequence rows.

## Training sources

The original release uses protein multiple-sequence alignments associated with UniRef50 families.

## Checkpoint parameters

The standard ESM-MSA-1b release is a distinct checkpoint from single-sequence ESM-2 models.

## Inputs and applications

Aligned homologous protein sequences sharing a column coordinate system. Alignment-conditioned representations, contact features and masked residue analyses.

## Limits and current evidence

Alignment depth, redundancy and preprocessing affect the model input and must be retained in comparisons. Primary Meta repository and original MSA Transformer paper were archived; native inference is pending.

[Primary project](https://github.com/facebookresearch/esm).
