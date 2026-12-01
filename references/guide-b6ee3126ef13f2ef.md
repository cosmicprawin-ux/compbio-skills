<!-- Authored procedural guidance; cited sources retain their own rights. -->

# ProtT5 reference

## Architecture and objective

T5-derived protein encoder-decoder models, with encoder-only extraction checkpoints available.

## Training sources

ProtTrans models were pretrained on BFD, with ProtT5 UniRef50 variants continued on UniRef50. The BFD and UniRef50 names identify different release histories.

## Checkpoint parameters

XL and XXL are distinct full-model scales, commonly about 3B and 11B parameters. An encoder-only checkpoint has fewer loaded parameters. The checked XL encoder emits width 1024.

## Inputs and applications

Uppercase amino acids separated by spaces, with an explicitly recorded mapping of rare/ambiguous residues and removal of EOS/padding. Per-residue or pooled sequence representations and supervised downstream models.

## Limits and current evidence

The encoder-only half checkpoint is a representation extractor. Token-mask scoring and sequence reconstruction are different model uses. No additional ProtT5 forward pass was needed.

[Primary project](https://github.com/agemagician/ProtTrans).

## Pretraining objective detail

The ProtT5 encoder card describes BART-like masked-language denoising, with 15% residue masking, as a modification to the original T5 span-denoising objective. The encoder-only release retains representations while omitting the decoder. Use a documented checkpoint-specific reconstruction convention before computing a sequence probability. [Original model card](https://huggingface.co/Rostlab/prot_t5_xl_half_uniref50-enc).
