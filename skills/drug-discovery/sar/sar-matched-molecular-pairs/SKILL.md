---
name: sar-matched-molecular-pairs
description: "Analyze same-assay structure–activity relationships using reconstructable single-cut matched molecular pairs, preserving stereochemistry, endpoint context and transformation direction."
---

# Review SAR and matched molecular pairs

Start with curated chemical states and traceable assay measurements. Record the compound, activity, assay, target and document identifiers before deriving pairs.

1. Check target species/construct, assay mapping confidence, endpoint, relation, units and source validity flags. Comparisons need compatible assay context. IC50, Ki and Kd remain distinct endpoints; a shared target ID does not make assays interchangeable.
2. Preserve chemical state, stereochemistry, isotopes and salt/parent decisions. Keep repeated measurements and censored bounds in the audit. Declare how exact values are selected or aggregated; do not silently select the most potent replicate.
3. Use a declared fragmentation policy and common-context/variable-size limits. Reconstruct each original molecule from the common and variable fragments and verify its chemical identity. Count compound pairs separately from alternative fragmentations of the same pair.
4. Keep transformation orientation explicit. For B minus A, delta pIC50 = log10(IC50_A / IC50_B), after converting both to compatible molar concentrations. Censored values produce bounds rather than exact deltas.
5. Inspect the actual pair, assay uncertainty and replicate consistency before labeling an activity cliff. An observed pairwise effect does not establish that a substitution will generalize to other scaffolds or assays.

## Reusable checks

Declare fragmentation rules, attachment/atom maps and exact chemical reconstruction before any matched-pair comparison. Use compatible same-assay exact IC50 observations for an exact delta; retain cross-assay/censored comparisons for separately justified interval/context review. No native fragmentation or comparison helper is supplied.

[Methods, selection and runtime](../../../../references/guide-ad2b23ba2e6d4dbc.md) records native API settings, source selection, repeated-record handling and limits. Link to the existing bioactivity-curation and chemical-identity skills for upstream preparation.

## Applying the evidence to the requested task

Return the requested pair table or transformation summary with independent compound-pair counts, attachment-point context, assay conditions and available effect uncertainty. Alternative fragmentations do not add independent pairs. The paper's study-specific sample-size/significance examples are not a universal pair-count gate.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/sar-matched-molecular-pairs.md)
