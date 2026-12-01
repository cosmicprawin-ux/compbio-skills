<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Ankh reference

## Architecture and objective

T5-derived encoder-decoder family with protein-specific architecture and pretraining optimization.

## Training sources

Original Ankh pretraining is based on UniRef50. The upstream project also lists later Ankh and Ankh3 variants, whose NLU and sequence-to-sequence objectives need release-specific records.

## Checkpoint parameters

The checked Ankh-large config has encoder width 1536, 48 encoder layers and 24 decoder layers. Ankh3 naming is retained separately.

## Inputs and applications

The documented embedding path tokenizes a list of residue characters with is_split_into_words=True and a matching attention mask. Encoder representations and supervised heads for sequence-level or residue-level labels, plus release-specific reconstruction or generation tasks.

## Limits and current evidence

Encoder embeddings from a T5 family do not define masked marginal residue probability. Verify padded-batch versus single-input consistency for the requested feature mode separately from decoder likelihood, generation or adaptation.

[Primary project](https://github.com/agemagician/Ankh).
