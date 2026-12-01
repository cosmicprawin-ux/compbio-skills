---
name: nmr-ensemble-restraint-review
description: "Pair a deposited protein NMR ensemble with its restraint file, audit atom and model mapping, and measure directly resolvable distance-restraint violations."
---

# Audit a deposited NMR ensemble and restraints

1. Bind the mmCIF, NMR-STAR or NEF file, and any validation report to the same deposition and revision. Inventory models and compare chain, residue and atom keys across the ensemble. Preserve author and label numbering, insertion codes and alternate or pseudoatom conventions.
2. Group rows by restraint list and ID before selecting a scoring method. Track member logic, distance bounds and model restrictions. Use the documented ambiguity and averaging rules for grouped or pseudoatom restraints when supported. Report unresolved mappings or unsupported restraint types with explicit counts.
3. For one uniquely named atom pair with ordinary lower and upper bounds, measure the distance in each eligible model in ångströms. Compute the excess outside the interval. Report the checked denominator and the violation threshold separately from the full deposited inventory.
4. Include wrong-deposition and missing-atom controls, plus a known above-bound distance. Compare with the official wwPDB report only if its file version, inclusion rules and evaluation conventions match. Conformers in a deposition share the underlying restraint set.

[wwPDB NMR validation method](https://pmc.ncbi.nlm.nih.gov/articles/PMC11162339/), [1D3Z archive entry](https://www.wwpdb.org/pdb?id=pdb_00001d3z)

## Applying the evidence to the requested task

Keep mapping completeness, distance-convention sensitivity and definitive restraint satisfaction as separate results. A mapping-only task can finish while the original averaging/pseudoatom correction remains unresolved. The 1D3Z aliases and sum/pooled-mean differences are deposition-specific diagnostics; inspect format, construct, grouping and conventions for a new STAR/NEF deposit.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/nmr-ensemble-restraint-review.md)
