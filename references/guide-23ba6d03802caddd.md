<!-- Authored procedural guidance; cited sources retain their own rights. -->

# ProtBERT reference

## Architecture and objective

Bidirectional BERT transformer with masked amino-acid prediction and no next-sentence pretraining objective.

## Training sources

The Rostlab/prot_bert card identifies UniRef100 training. The prot_bert_bfd card describes a separate BFD checkpoint.

## Checkpoint parameters

Read exact layer, width, position and vocabulary settings from the named model config.

## Inputs and applications

Uppercase, space-separated residues with documented rare-residue normalization and BERT special tokens. Protein or residue embeddings and downstream fine-tuning.

## Limits and current evidence

ProtBERT and ProteinBERT are independently developed models with different architectures and training targets. Public model cards and ProtTrans documentation were collected; new runtime validation is pending.

[Primary project](https://huggingface.co/Rostlab/prot_bert).
