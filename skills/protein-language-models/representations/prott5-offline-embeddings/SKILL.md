---
name: prott5-offline-embeddings
description: "Run the cached ProtT5 encoder and verify residue spacing, special-token removal and exact per-residue export."
---

# Extract ProtT5 residue embeddings offline

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Record the exact Rostlab checkpoint, encoder class and tokenizer family. For the pinned SentencePiece setup, separate residues with spaces and preserve the normalization policy. Apply any ambiguity replacement explicitly and document the affected positions.
2. Use attention and special-token masks to identify retained rows, including when sequences of different lengths share a batch. Verify one row per residue, finite features and shape before pooling.
3. Save the original sequence digest, row-to-residue positions, dtype, model path and package versions. Reopen the residue and pooled exports, and compare against a single-sequence control.

## Practical contract and result

Those are historical backend/input-specific results. Return original and normalized sequence maps, space-separated tokenizer input, attention/special-token masks, row positions, encoder/checkpoint/dtype and reopened residue/pooled artifacts. Verify any U/Z/O/B replacement against the named card and record affected residues.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/prott5-offline-embeddings.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/prott5-offline-embeddings.md)
