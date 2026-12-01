---
name: plm-masked-variant-scoring
description: "Calculate and interpret protein masked marginal mutation scores with explicit wild-type checks, residue offsets and conditioning."
---

# Masked variant scoring

1. Pin the checkpoint, sequence and scoring convention. Validate the WT residue and map its coordinate into token space.
2. For a masked marginal, mask the selected residue and calculate log p(mutant given context) minus log p(WT given context).
3. Record any multi-mutant approximation, structure conditioning and normalization. Preserve self-score and same-context reversal controls with any experimental calibration.

## Practical reference

Read [public source metadata](../../../../citations/by-skill/plm-masked-variant-scoring.md) for concrete definitions, checks and examples.

It verifies scoring mechanics for that position.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

For one-based sequence position p, verify sequence[p−1]; in the tested one-BOS ESM convention its token index is p. Test both endpoints and self-substitution. A same-position masked log-odds can be computed by subtracting the two logits because the common normalizer cancels. Whole-sequence PLL instead sums actual normalized masked conditionals over every residue, including both endpoints. For raw sequence length L with one BOS, iterate raw indices j=0..L-1, mask token j+1 and score the original residue sequence[j]. The pinned historical example's `pseudo-ppl` loop and target indexing do not implement that complete mapping, so verify them before reusing the example; mutant/WT PLL differences use each sequence's own context. Do not extend the same-context reversal identity to different contexts or infer epistasis from WT-context marginal sums.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-masked-variant-scoring.md)
