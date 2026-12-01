---
name: esm2-residue-embeddings
description: "Extract and verify residue-level and mean embeddings from a cached ESM-2 checkpoint without remote inference."
---

# Frozen ESM-2 embeddings

1. Record the sequence source, checkpoint and digest, model layer, runtime, device, and precision. Use the trusted local weights and loader. Validate the alphabet, record the sequence length, and reject unsupported tokens or silent truncation.
2. Check the token sequence against the input residues and the documented boundary and padding tokens. Extract the named layer, retain the residue positions, and pool only residue features.
3. Keep residue and pooled outputs with their positions. Compare single-sequence and batched runs with declared tolerances on a fixed illustrative case. Reopen the numeric artifact and confirm the shapes, dtype, and finite values.

Retain the original native layer 33 float32 profile: 1CRN 46 × 1280 and 1UBQ 76 × 1280, with exact CPU single/batch parity in those exports. Return numeric residue/pooled arrays and their residue positions after readback; use declared tolerances when runtime/device/precision change.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esm2-residue-embeddings.md)
