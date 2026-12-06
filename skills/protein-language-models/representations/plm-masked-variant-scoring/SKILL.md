---
name: plm-masked-variant-scoring
description: "Calculate and interpret protein masked marginal mutation scores with explicit wild-type checks, residue offsets and conditioning."
---

# Masked Variant Scoring with Protein Language Models

Compute zero-shot masked-marginal mutation log-odds and whole-sequence pseudo-log-likelihood (PLL) with verified wild-type residues, exact BOS token offsets, and algebraic self/reversal controls.

## Decision Procedure & Commands

1. **Pin checkpoint, wild-type sequence, and scoring convention:** Record exact model/tokenizer, whether scoring is single-site **masked marginal** (`log P(mut | x_{-p}) - log P(wt | x_{-p})`), **wild-type marginal** (unmasked), or **whole-sequence PLL** (`sum_{j=0}^{L-1} log P(x_j | x_{-j})`).
2. **Validate WT residue and BOS offset before masking:** For 1-based position `p` (`1..L`), assert `seq[p - 1] == wt_aa`. In standard 1-BOS encoders (e.g., ESM-2 / ESM-1v), token index for 1-based position `p` is `p` (raw 0-based index `j` maps to token `j + 1`).
3. **Compute masked marginal score and run self-score / reversal controls:**

```python
import torch, torch.nn.functional as F

def masked_marginal_llr(model, alphabet, seq: str, pos_1based: int, wt: str, mut: str) -> float:
    assert seq[pos_1based - 1] == wt, f"WT mismatch at {pos_1based}: expected {wt}, got {seq[pos_1based - 1]}"
    _, _, toks = alphabet.get_batch_converter()([("wt", seq)])
    toks_masked = toks.clone()
    toks_masked[0, pos_1based] = alphabet.mask_idx       # 1-BOS convention: token idx == pos_1based
    with torch.no_grad():
        logits = model(toks_masked)["logits"][0, pos_1based]
    log_probs = F.log_softmax(logits, dim=-1)            # note: same-site diff equals logit[mut] - logit[wt]
    return float(log_probs[alphabet.get_idx(mut)] - log_probs[alphabet.get_idx(wt)])
```

4. **Handle whole-sequence PLL and multi-mutants carefully:** For PLL over raw length `L`, iterate `j = 0..L-1`, mask token `j + 1`, and sum `log_softmax(logits[j+1])[tok(seq[j])]` including **both endpoints (`j=0` and `j=L-1`)**—never skip N/C-terminal residues. For multi-mutants, additive WT-context marginal sums cannot capture epistasis; comparing mutant vs WT PLL requires scoring each sequence in its own context.

## Sanity Ranges & Worked Checks

| Control / Property | Expected Exact Behavior | Diagnostic Failure |
| --- | --- | --- |
| Self-substitution (`wt == mut`) | `LLR(wt -> wt) == 0.0` exactly | Nonzero signals indexing or token lookup bug |
| Same-context reversal | `LLR(A -> B | x_{-p}) == -LLR(B -> A | x_{-p})` | Holds ONLY at identical masked context, NOT across different sequences |
| Endpoint check (`p=1` and `p=L`) | `seq[0]` at token `1`; `seq[L-1]` at token `L` (never `BOS`/`EOS`) | Off-by-one scores BOS/EOS tokens silently |
| Same-position normalizer | `log_p[mut] - log_p[wt] == logit[mut] - logit[wt]` | Disagreement indicates wrong axis for softmax |
| Typical score magnitude | Single-mutant LLR commonly `[-15, +5]` nats (natural log) | Record `ln` vs `log2`/`log10` base explicitly |

## Stop / Reject Conditions

- **Reject** any mutation table where `seq[pos - 1] != wt_aa` (numbering offset between UniProt, PDB author IDs, and construct sequence).
- **Reject** inferring epistasis from sums of single-site WT masked marginals, or claiming calibrated `ΔΔG` (kcal/mol) from raw dimensionless LLR without assay-specific calibration.
- **Stop** if a PLL script omits `j=0` or `j=L-1` (verify endpoint coverage explicitly).

## Acceptance Output

Return checkpoint/tokenizer identity, scoring convention (`masked marginal` vs `PLL`, log base), WT validation summary, self-score/endpoint control receipts, multi-mutant approximation note, and mutation score table. See [model selection guide](../../../../references/guide-57e12f75ff7309b6.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-masked-variant-scoring.md)
