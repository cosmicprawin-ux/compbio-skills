---
name: esm3-model-basics
description: "Use ESM-3 with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ESM-3 with its checkpoint contract

Multimodal transformer using iterative masked denoising over sequence, discretized structure and function-related tracks. The public paper describes sequence, predicted/experimental structure and function annotations. Its enlarged dataset totals are 3.15B sequences, 236M structures and 539M proteins with function annotations. The released open model uses a documented subset and release restrictions. [Primary documentation](https://github.com/evolutionaryscale/esm).

1. Choose the track and exactly which sequence, structure or function conditions are supplied.
2. Keep chain boundaries and residue mappings consistent across tracks, and validate coordinate length and atom ordering.
3. Use SDK mask conventions and check decoded outputs for unresolved masks, preserved fixed sites and the actual requested track.

## Model details

Read [the checkpoint reference](../../../../references/guide-100bdc40c700b219.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Missing tracks use native defaults; coordinate decoding, structure generation and function inference remain untested. Raw sequence-tokenizer masking uses its mask token, while user prompts may use underscores that an adapter normalizes. Structure plausibility and function require independent checks.

## Additional decision checks

- For esm3 multimodal generation and input-dependent scope, read [public source metadata](../../../../citations/by-skill/esm3-model-basics.md). Declare supplied/masked tracks, atom convention and fixed-site constraints for an ESM3 prompt.

Keep raw atom37 coordinates separate from discretized structure-track tokens and their 4096-entry vocabulary. An ESMProtein prompt must bind supplied and omitted tracks to one chain-aware residue map. Return only the requested track artifact and its unresolved-mask/fixed-site audit; sequence-only native embeddings/logits do not establish coordinate decoding.

## SDK and checkpoint version boundary

Keep SDK release, named model/checkpoint and training cutoff separate. Biohub esm3.4.3 (2026-11-09) raises its Transformers requirement to>=5.16; this is a requirement of that newly selected SDK stack, not a retrospective change to the retained historical backend. Pin a compatible SDK/Transformers/model-card combination and recheck only the requested mode before migration. ESMFold2 releases or fast/big modes do not constitute a new ESM3/ESMC checkpoint. [Official releases](https://github.com/evolutionaryscale/esm/releases).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esm3-model-basics.md)
