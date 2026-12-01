---
name: query-anchored-conservation
description: "Audit query-coordinate conservation profiles from related protein alignments with explicit gap occupancy, residue frequencies, duplicate handling and insertion assumptions."
---

# Review query-anchored conservation

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Pin sequence identities, lengths, construct coverage and inclusion criteria. Choose an alignment appropriate to sequence similarity and domain architecture. Record scoring and gap penalties and inspect ambiguous regions before treating columns as homologous sites.
2. Preserve an explicit map from alignment columns to the ungapped query. Keep query gaps and insertions visible. Verify that every aligned row recovers its input when gaps are removed.
3. State how gaps and ambiguous residues affect occupancy and entropy. Report frequencies with effective support and the actual weighting rule. Removing exact duplicate influence addresses duplication alone. Relatedness and phylogenetic imbalance require additional treatment when relevant.
4. Check a duplicate-row control, all-gap columns and invalid input symbols. Report uncertain columns and distinguish descriptive agreement in the supplied set from evolutionary-rate or functional inference.

## Additional decision checks

- For search/alignment coverage and complex chain pairing, read [public source metadata](../../../../citations/by-skill/query-anchored-conservation.md). For search/alignment retain database release, query identity, bidirectional coverage, domain architecture and row-selection/pairing rules.

These checks preserve the original native/evidence scope.

## Practical result and retained limits

The historical CDK1/CDK2/CDK5 illustrative case uses global BLOSUM62 pairwise alignment to CDK2, gap open -10 and extension -0.5, with insertion slots padded without further local alignment. The 306-column result preserves 298 query positions; these are illustrative case settings, not a universal MSA recipe. Return alignment-to-query coordinates, recoverable input rows, insertion/gap policy, occupancy/frequencies/entropy and effective weights. Exact-duplicate inverse-multiplicity weighting does not correct phylogenetic imbalance or establish evolutionary rates.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/query-anchored-conservation.md)
