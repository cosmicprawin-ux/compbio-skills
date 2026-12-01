---
name: prott5-model-basics
description: "Use ProtT5 with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ProtT5 with its checkpoint contract

T5-derived protein encoder-decoder models, with encoder-only extraction checkpoints available. ProtTrans models were pretrained on BFD, with ProtT5 UniRef50 variants continued on UniRef50. The BFD and UniRef50 names identify different release histories. [Primary documentation](https://github.com/agemagician/ProtTrans).

1. Resolve BFD versus UniRef50 and full encoder-decoder versus encoder-only weights.
2. Verify spaced-residue input and the output row count after EOS/padding removal.
3. Use a decoder-compatible objective for sequence likelihood or generation and retain that convention with scores.

## Model details

Read [the checkpoint reference](../../../../references/guide-b6ee3126ef13f2ef.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

No additional ProtT5 forward pass was needed. The encoder-only half checkpoint is a representation extractor. Token-mask scoring and sequence reconstruction are different model uses.

## Pretraining objective detail

The ProtT5 encoder card describes BART-like masked-language denoising, with 15% residue masking, as a modification to the original T5 span-denoising objective. The encoder-only release retains representations while omitting the decoder. Use a documented checkpoint-specific reconstruction convention before computing a sequence probability. [Original model card](https://huggingface.co/Rostlab/prot_t5_xl_half_uniref50-enc).

For the documented encoder extraction, record U/Z/O/B→X replacement when used, retain its map, and remove EOS/padding per record. The inspected XL encoder emits width 1024; the full XL/XXL parameter counts do not describe encoder-only loaded weights. Return residue/pooled features or explicitly defined decoder scores as separate artifacts.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/prott5-model-basics.md)
