---
name: plm-window-cache-audit
description: "Audit long-sequence residue coverage and PLM cache eligibility across checkpoints, extraction modes and structural inputs."
---

# Audit PLM windowing and cached feature identity

Define the sequence and residue map, checkpoint fingerprint, tokenizer, layer/pooling, dtype, mask/special-token policy and sequence-only or structure-conditioned mode before cache reuse. Equal feature width does not establish equivalent representations.

For windowed sequences retain zero/one-based conventions, overlap, length limits, per-residue coverage and reconstruction policy. Compare reconstruction on an independently known residue-indexed illustrative case. Chunking creates a different context from a full-chain forward; a pipeline-specific window length is not a universal model limit.

Bind the data bytes and shape to the complete input contract. For multimodal inputs include coordinates/structure tracks and their mapping/fingerprint. Reopen numeric arrays safely and check dtype, finiteness and residue axes. An archived model registry or a saved metadata receipt retains its tested modes; it does not certify current environment readiness or every generation/fine-tuning capability.

## Checks and output

Apply the recipe/content/window checks described here: validate exact identities, half-open bounds, compatible widths, finite arrays, overlap policy and complete residue coverage. Receipt identity alone does not validate array content; no cache/merge API is bundled.

## Related methods and tested scope

[plm-tokenizer-input-contracts](../plm-tokenizer-input-contracts/SKILL.md), [plm-embedding-analysis](../plm-embedding-analysis/SKILL.md), [scientific-array-artifacts](../../../scientific-computing/data/scientific-array-artifacts/SKILL.md).

## Practical contract and result

For window merging, require zero-based half-open (start,end) intervals, arrays with end-minus-start rows and equal feature widths. Reject invalid/duplicate bounds, nonfinite retained arrays and uncovered residues. Combine overlaps by the declared rule and return per-residue coverage counts. Bind checkpoint/sequence identity, model/input/extraction mode, dtype, tokenizer and windows; structure-conditioned inputs need structure identity too. A receipt match does not replace array-content validation or make windowed inference full-chain context.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/plm-window-cache-audit.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-window-cache-audit.md)
