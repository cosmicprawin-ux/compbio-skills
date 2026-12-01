---
name: native-ms-charge-envelope-review
description: "Review native intact-mass charge ensembles, candidate neutral masses and charge or adduct ambiguities."
---

# Review native MS charge envelopes

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Pin the calibrated spectrum, preprocessing, ion polarity, charge carriers, adduct policy, and source and activation conditions. Inspect the raw m/z range, peak shapes, baseline and centroid method.
2. Map supported charge states to neutral masses using the matching charge-carrier mass. Require mutually consistent evidence across adjacent and distinct peaks when possible. Reconstruct the predicted charge envelope and compare it with the original spectrum.
3. Check alternate charge assignments, harmonic overlaps, adduct series and unresolved species. A single unshared peak can be insufficient for assigning a higher oligomer. Use an independent mass measurement as context and record any sample or method differences.
4. Report uncertainty from calibration and processing as appropriate. Peak heights and narrow charge-assignment spread alone do not establish solution abundance or absolute mass accuracy.

[Native MS and deconvolution methods](https://pubmed.ncbi.nlm.nih.gov/35657593/)

## Additional decision checks

- For ms uncertainty and assignment ambiguity, read [public source metadata](../../../../citations/by-skill/native-ms-charge-envelope-review.md). Keep MS identification/assignment levels, charge/adduct conventions, peptide/protein mapping and replicate dependencies explicit.

These checks preserve the original native/evidence scope.

## Retained interpretation checks

Keep MS identification/assignment levels, charge/adduct conventions, peptide/protein mapping and replicate dependencies explicit. A spectrum-match FDR is not automatically residue-pair/protein-pair FDR. Withhold ambiguous mass/charge assignments rather than adding apparent species to complete a table.

## Historical qualification

Require enough distinct, independently attributable charge-state evidence for each species candidate and preserve shared/ambiguous peaks. A mass from another sample/method is not matched validation. Report withheld species and assignment uncertainty.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/native-ms-charge-envelope-review.md)
