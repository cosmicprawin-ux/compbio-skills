---
name: plm-representation-contracts
description: "Choose and audit protein representations from pretrained language models, including corpus/objective provenance, residue mapping, masked pooling and cache identity."
---

Use for scientific representation decisions or embedding handoffs. Keep runtime capabilities and site operations in the separate execution context.

For model-family detail, consult [model and tensor contracts](../../../../references/guide-60997f10c283db02.md). Bind the intended task to residue or protein observations, then distinguish an amino-acid reconstruction objective from an independent biological endpoint. Corpus size and model size alone do not establish transfer quality.

Record exact checkpoint/config/tokenizer hashes, release/repository revision, input sequence hash, structure/annotation tracks, layer, pooling, normalization, dtype, dimensions and residue identity map. Treat a cache without those fields as unverified; retain contradictions rather than correcting original metadata. A sequence-only input to a multimodal model still needs its omitted-track conventions recorded.

For extraction, use the checkpoint's own tokenizer and a mask derived from actual residue positions, excluding every padding/special token. Verify unpadded residue count, finite output, single versus padded-batch agreement and saved-array readback. Do not assume a fixed BOS/EOS slice across families. Unknown amino acids and chunked long sequences require declared treatment.

For similarity/retrieval, align representation provenance and normalization, exclude exact-sequence self matches and define query/gallery families and positives before selecting a layer or pooler. Mean pooling is a useful baseline, not evidence that cosine distance measures biological function. Read [public source metadata](../../../../citations/by-skill/plm-representation-contracts.md) for the original methods and the distinct 2026 ProtSent preprint scope.

It validates export mechanics; two proteins do not establish biological neighborhood quality.

For H[B,T,D] and biological-residue mask M[B,T], pooled Z[B,D] is sum_t(M_bt H_btd)/sum_t(M_bt); select eligible rows before reducing and reject empty masks. An attention mask can include BOS/EOS, so it is not itself the biological mask. Window embeddings do not equal full-context inference: preserve retained ranges, overlap reassembly and the output map. Return the tensor/cache receipt and requested representation artifact; no retrieval benchmark is required merely to export or inspect a valid array.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-representation-contracts.md)
