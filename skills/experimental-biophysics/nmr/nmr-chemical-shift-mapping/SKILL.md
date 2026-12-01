---
name: nmr-chemical-shift-mapping
description: "Map deposited NMR chemical-shift assignments across BMRB condition, sequence and atom identifiers to matching coordinate models."
---

# Map assigned NMR chemical shifts

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Retain the entry, chemical-shift list, entity assembly, isotope, experiment, conditions and reference metadata. Read NMR-STAR with a compatible parser or the official structured export. Keep original ppm values, error and ambiguity fields, including missing markers.
2. Match the deposited construct sequences before mapping residue and atom names. Cross-check the target chain's label and author numbering, including insertion codes and tags. Where a proton or pseudoatom requires a translation, use a documented naming map and keep that result distinct from exact matches.
3. Count fully matched, partially matched and unresolved assignments independently at the residue and atom levels. Where an ensemble is available, state which models contain the mapped atom. An unknown atom name or sequence conflict must leave the mapping unresolved.
4. Keep separate conditions and reference conventions when comparing shifts. A naming match establishes correspondence. It does not evaluate chemical-shift agreement with a structural model.

[NIH BMRB-format chemical shift table guidance](https://spin.niddk.nih.gov/bax-apps/nmrserver/csFormat.html)

## Additional decision checks

- For nmr generality beyond one deposit, read [public source metadata](../../../../citations/by-skill/nmr-chemical-shift-mapping.md). For NMR map the source format, construct, conditions, restraint grouping/logic and averaging conventions before scoring.

These checks preserve the original native/evidence scope.

## Retained interpretation checks

For NMR map the source format, construct, conditions, restraint grouping/logic and averaging conventions before scoring. Separate model/atom-key correspondence, raw spectral processing and restraint satisfaction. Expand formats/cases only when useful; preserve the1D3Z-specific conventions without making them universal.

## Historical qualification

Validate sequence/residue/atom-name correspondence separately from backcalculation and structural accuracy. Missing shift-error fields remain unknown; correct identifier mapping does not create experimental uncertainties.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/nmr-chemical-shift-mapping.md)
