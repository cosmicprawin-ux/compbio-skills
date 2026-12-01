---
name: plm-tokenizer-input-contracts
description: "Verify model-specific amino-acid and structure token inputs, residue offsets, special tokens, padding and coordinate track lengths."
---

# Tokenizer input contracts

1. Match tokenizer and checkpoint revision. Validate raw residue count, supported symbols and special-token count before applying a model.
2. Use spaced residues for the documented ProtT5 path, residue lists for Ankh, and joint AA/3Di pairs for SaProt. Track any rare-residue replacement.
3. Reconstruct the residue axis after tokenization and preserve invalid or missing structure markers. Validate coordinate track length and chain boundaries independently.

## Practical reference

Read [public source metadata](../../../../citations/by-skill/plm-tokenizer-input-contracts.md) for concrete definitions, checks and examples.

Earlier native tokenizer contracts are retained. Native SaProt and Ankh forwards now verify residue masks against outputs, including the shorter padded record. ESM3 sequence-only forwards verify BOS/residue/EOS shape and explicit one-site masking. Structure-coordinate and generation-specific contracts retain their separate evidence limits.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

## Additional decision checks

- For long sequences, masks and batching, read [public source metadata](../../../../citations/by-skill/plm-tokenizer-input-contracts.md). Validate lengths, alphabet, special/padding tokens, attention masks and residue axes before batch/chunk processing.

Keep the original sequence and a separately normalized model input with every replacement and an explicit source-residue → sequence-position → token-position map. Author residue 15A remains distinct from 15. Parse A3M insertions/gaps before treating an alignment as a single sequence. Derive each record's biological residue mask from the active tokenizer; test the short padded record and distinguish attended special tokens from residues. Preserve logit vocabulary axes and generation fixed-site checks in the requested output.

## Transformers v5 migration check

When deliberately migrating a Hugging Face backend to v5, verify the complete special-token mask and per-record residue map again. The v5.19.0 migration guide changes tokenizer backends and makes special_tokens_map contain named tokens only; extra_special_tokens holds additional ones. Do not construct the residue mask from named-token fields alone. Preserve original normalized inputs and test the short padded record against the unchanged checkpoint contract. [Versioned migration guide](https://github.com/huggingface/transformers/blob/v5.19.0/MIGRATION_GUIDE_V5.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-tokenizer-input-contracts.md)
