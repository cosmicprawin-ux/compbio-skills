---
name: amber-ti-output-review
description: "Use when determining whether archived lambda-state MDOUT files support TI integration."
---

# Review native Amber TI outputs

## Decision procedure

Start from scientific MDOUT and resolved input decks, not batch stderr names. Bind every lambda record to topology, transformation map, physical leg, charge/soft-core convention, timestep and state. Separate heating, equilibration and production; retain repeated attempts independently.

Confirm finite DV/DL samples, intended state coverage, usable production times and termination status. A timings banner or a DV/DL marker is eligibility evidence only. Check time-series correlation, integration quadrature and state/end-point sensitivity before estimating an integral.

For binding, require matched complex and solvent transformations and all applicable corrections. Withhold an integrated free energy when only a partial state set or marker inventory is available. Preserve missing states as missing, and report what would make the archive eligible.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://ambermd.org/Manuals.php](https://ambermd.org/Manuals.php)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC4420631/](https://pmc.ncbi.nlm.nih.gov/articles/PMC4420631/)

Source instructions, data, model weights and scientific evidence retain their own rights and validation boundaries.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-ti-output-review.md)
