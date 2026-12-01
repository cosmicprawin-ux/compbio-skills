---
name: proteinmpnn-model-basics
description: "Use ProteinMPNN backbone-conditioned design, verify fixed/tied sequence constraints and distinguish recovery or refolding from measured design success."
---

# Use ProteinMPNN with its checkpoint contract

Geometric message-passing encoder and autoregressive sequence decoder conditioned on protein backbone coordinates. The public training release contains experimental PDB biological assemblies dated 2 August 2021, filtered by structural quality. Specific vanilla, soluble and specialized weights have different training choices. [Primary documentation](https://github.com/dauparas/ProteinMPNN).

1. Identify the backbone atom convention, chains and missing-coordinate masks.
2. Set designed/fixed chains, fixed positions, temperature and seed before decoding.
3. Verify output sequence length, fixed positions and native score convention, then assess structures independently when interpreting a design. In the official script, `score` is mean negative log probability over valid designed positions (lower is more probable), while `global_score` averages over all valid backbone positions. Preserve the actual mask/denominator and decoding settings; a zero-eligible-position mean is undefined.

## Model details

Read [the checkpoint reference](../../../../references/guide-430458f0e408869f.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

ProteinMPNN is structure-conditioned inverse folding. Conditional likelihood and sampled sequence recovery require independent evidence for stability or activity; bind actual backbone, chain/mask and checkpoint.

## Additional decision checks

- For complete backbone-to-sequence-to-refold handoff, read [public source metadata](../../../../citations/by-skill/proteinmpnn-model-basics.md). Bind generated backbone, fixed motif map, sequence proposals and refolding inputs with immutable design IDs.

## Paper-grounded decision extension

- **SC-M1**: Declare designed/fixed chains, residue-index mapping and tied-position groups before decoding; verify lengths, fixed identities and tied groups on each actual output sequence. Architecture supports conditional sequence generation; this does not validate binder specificity, active-site chemistry or ligand-conditioned design.
- **SC-M2**: Keep conditional likelihood, native recovery, predicted refolding and experimental structural/function/developability evidence as distinct outcome levels. Record checkpoint noise variant and sampling temperature when comparing recoveries. Backbone noise and inference temperature alter recovery; published experimental successes do not validate a new sequence or universal design-score threshold.

Consult [source-located decisions](../../../../references/guide-a6a565e0ccfdefc9.md) when applying these branches. [public source metadata](../../../../citations/by-skill/proteinmpnn-model-basics.md) preserves original a separately chosen implementation and negative scope. Source-context review does not qualify a different implementation or establish scientific performance.

For multichain or symmetric design, declare and verify tied-position groups as well as fixed chains/positions, using a per-chain residue map. Return sampled sequences, constraint audits and the native conditional score convention. Keep conditional likelihood, native recovery, refolding agreement and experimental stability/function/developability as separate outcome levels; checkpoint noise and sampling temperature alter recovery. A v_48_* name describes neighborhood/noise settings, not billions of parameters.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/proteinmpnn-model-basics.md)
