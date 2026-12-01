---
name: esm-token-pooling
description: "Verify ESM-2 input tokenization, truncation, padding, and mean pooling of residue token features."
---

# ESM tokenization and residue pooling

1. Pin the tokenizer vocabulary revision and report library version and special-token IDs. Record raw and retained residue lengths. Budget boundary tokens before imposing a token limit; distinguish residue truncation from padding.
2. Define an eligible-residue mask from attention_mask AND NOT special_tokens_mask, with the actual tokenizer's conventions. Verify the represented residue map and reject a sequence with zero eligible tokens. Select or mask values before reduction so excluded NaNs cannot contaminate a mean; multiplying NaN by zero is insufficient.
3. Pool only eligible residue rows and record the reduction definition, lengths, dimensions and numeric precision. Check batched and individual pooling on the same residue features under a declared tolerance, including unequal lengths/padding and truncation cases. Synthetic feature widths test arithmetic only, not a model's embedding dimension or biological accuracy.
4. For model-derived features, additionally bind checkpoint, layer, sequence/residue keys, runtime/device, special-token handling and any chunk-overlap policy. Preserve numeric artifact identities and undefined/rejected cases. No tokenizer/model weights or executable pooling helper is supplied.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esm-token-pooling.md)
