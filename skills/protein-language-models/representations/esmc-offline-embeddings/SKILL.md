---
name: esmc-offline-embeddings
description: "Run a pinned local ESM-C model and verify residue token mapping, batch consistency, and embedding export."
---

# Extract ESM-C residue embeddings offline

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Resolve the real checkpoint directory and tokenizer files before allocating compute. Record the backend, package versions, checkpoint identity and input sequence digest. Empty cache directories are useful discovery clues.
2. Use the matching local tokenizer and encoder interface. Mask excluded tokens with both the attention mask and the special-token mask. Verify one retained output row per residue and the expected feature width.
3. Record CPU/GPU dtype and actual hardware. Verify a small single-versus-batch comparison and reopen the output arrays with the saved residue positions.

## Practical contract and result

Check checkpoint/SDK/tokenizer, device/precision and CPU instruction compatibility independently. Validate masked batch-versus-single consistency and numeric export readback for the actual requested inputs; output dimensions alone do not establish checkpoint identity. Return residue and pooled arrays with exact sequence/checkpoint/layer, masks and source/serialization hashes. No cached output or native embedding result is distributed.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/esmc-offline-embeddings.md) records changes and actual inspected sources; the public citation page supplies source context.

## SDK and checkpoint version boundary

Keep SDK release, named model/checkpoint and training cutoff separate. Biohub esm3.4.3 (2026-11-09) raises its Transformers requirement to>=5.16; this is a requirement of that newly selected SDK stack, not a retrospective change to the retained historical backend. Pin a compatible SDK/Transformers/model-card combination and recheck only the requested mode before migration. ESMFold2 releases or fast/big modes do not constitute a new ESM3/ESMC checkpoint. [Official releases](https://github.com/evolutionaryscale/esm/releases).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esmc-offline-embeddings.md)
