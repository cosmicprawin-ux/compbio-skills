---
name: ankh-model-basics
description: "Use Ankh with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use Ankh with its checkpoint contract

T5-derived encoder-decoder family with protein-specific architecture and pretraining optimization. Original Ankh pretraining is based on UniRef50. The upstream project also lists later Ankh and Ankh3 variants, whose NLU and sequence-to-sequence objectives need release-specific records. [Primary documentation](https://github.com/agemagician/Ankh).

1. Pin the exact Ankh generation, config and encoder/decoder use.
2. Verify the character-list tokenizer contract and exclude EOS/padding from residue outputs.
3. Implement likelihood or generation using the checkpoint objective and documented decoding convention.

## Model details

Read [the checkpoint reference](../../../../references/guide-808afac2ed220b4b.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Check padded-batch versus single-input behavior for the actual requested encoder mode. A T5 encoder embedding is not a masked marginal residue probability, decoder likelihood, generation or adapter validation.

Return the encoder residue map, per-record special-token mask and output identity for embedding work. The inspected Ankh-large encoder width is 1536; decoder likelihood/generation, Ankh3 release behavior and adaptation need their own compatible objective and evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ankh-model-basics.md)
