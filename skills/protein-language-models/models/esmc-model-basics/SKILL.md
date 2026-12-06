---
name: esmc-model-basics
description: "Use ESM C with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ESM C with its checkpoint contract

Sequence transformer trained by masked amino-acid prediction for representation learning. Natural-protein sequence collections are described in the ESM C release and associated paper. The downloaded model card does not enumerate every constituent dataset release, so checkpoint-specific corpus provenance remains attached to the release source. [Primary documentation](https://github.com/evolutionaryscale/esm).

1. Use the ESMC-compatible SDK or Transformers version for the chosen checkpoint.
2. Verify residue count after masking special tokens and confirm batch-versus-single output compatibility.
3. Pin the embedding layer, numerical dtype and pooling rule before comparing downstream features.

## Model details

Read [the checkpoint reference](../../../../references/guide-db0daa809cbb8d30.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

An ESMC package name or an asset folder is insufficient to establish loader compatibility. Its sequence representations need separate evaluation for a chosen biological endpoint.

The inspected 600M configuration has 36 layers, width 1152 and 18 attention heads. Return features with the active checkpoint/configuration and per-record masks; this configuration is not a promise about other ESMC scales.

## SDK and checkpoint version boundary

Keep SDK release, named model/checkpoint and training cutoff separate. Biohub esm3.4.3 (2026-11-09) raises its Transformers requirement to>=5.16; this is a requirement of that newly selected SDK stack, not a retrospective change to the retained historical backend. Pin a compatible SDK/Transformers/model-card combination and recheck only the requested mode before migration.

ESMFold2 releases or fast/big modes do not constitute a new ESM3/ESMC checkpoint. [Official releases](https://github.com/evolutionaryscale/esm/releases).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esmc-model-basics.md)
