---
name: plm-multimodal-prompt-intake
description: "Prepare and validate protein sequence, structure and function conditioning tracks for a multimodal model."
---

# Multimodal prompt intake

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Choose the named output track and checkpoint, and inventory supplied versus masked information.
2. Map sequence positions to chain-aware coordinates and annotations. Validate atom convention, missing coordinates, prompt masks and function vocabulary.
3. Define fixed-site checks and output validation before generating candidates. Keep conditioning evidence and any derived structure confidence with the result.

ESM3-open 1.4B now also passes actual sequence-only forward and masked sequence logits with absent tracks defaulted. This does not establish structure-conditioned forward equivalence, coordinate decoding, function annotations or full multimodal generation.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

## Additional decision checks

- For esm3 multimodal generation and input-dependent scope, read [public source metadata](../../../../citations/by-skill/plm-multimodal-prompt-intake.md). Declare supplied/masked tracks, atom convention and fixed-site constraints for an ESM3 prompt.

These checks preserve the original native/evidence scope.

## Practical contract and result

A prompt receipt identifies supplied and masked sequence/structure/function tracks, output track, checkpoint, chain-aware residue and atom map, absent coordinates and fixed-site expectations. Sequence logits, structure tokens and decoded coordinates are distinct artifacts. For a sequence-only request, return that permitted artifact and its tested scope; coordinate-generation claims additionally require actual supported decoding/export and structural checks. Finite structure logits cannot substitute for a coordinate file.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/plm-multimodal-prompt-intake.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-multimodal-prompt-intake.md)
