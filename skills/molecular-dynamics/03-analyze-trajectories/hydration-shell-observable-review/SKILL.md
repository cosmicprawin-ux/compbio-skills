---
name: hydration-shell-observable-review
description: "Use for water occupancy, shell definitions and identity-resolved residence reviews."
---

# Review hydration-shell observables

## Decision procedure

Declare the molecular target, topology atom/residue keys, frame range, imaging, distance units and cutoff before counting. Distinguish oxygen-only proximity from whole-water proximity: an H atom can bring a water residue inside a shell whose oxygen lies outside. In CPPTRAJ <@ selects atoms by distance and <: expands qualifying residues. Validate the mask on coordinates after the recorded imaging operation. CPPTRAJ distance-mask cutoffs are in Å. Only the mask action updates distance selections per frame in the reviewed syntax; other uses require a declared reference frame and must not be reported as dynamic per-frame shell membership.

Keep a zero result. Any selected positive control must state how it was selected. Report counts by frame and the definition, rather than turning four frames into occupancy uncertainty or a residence time.

For residence, preserve water identities across periodic transformations, define continuous versus intermittent survival and gap tolerance, and require a suitable physical timebase. Grid density or GIST thermodynamics needs the appropriate normalization, reference state and sufficient sampling; shell-count mechanics cannot supply those quantities.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://amberhub.chpc.utah.edu/atom-mask-selection-syntax/](https://amberhub.chpc.utah.edu/atom-mask-selection-syntax/)

Source instructions, data, model weights and scientific evidence retain their own rights and validation boundaries.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/hydration-shell-observable-review.md)
