---
name: crystal-packing-contact-review
description: "Check crystallographic packing contacts using the deposited space group, unit cell, symmetry operations and lattice translations with auditable atom identities."
---

# Review crystallographic packing contacts

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Start with the deposited asymmetric unit and crystal cell. Record the model, space-group setting, coordinate convention and atom selection. Resolve alternate sites and occupancy for the question, and keep insertion codes and chain identities in every contact record.
2. Apply the crystal operations in fractional coordinates and retain integer lattice shifts. Determine bounded translation ranges from the fractional coordinate extents and the Cartesian cutoff. Do not assume that a one-cell translation search covers coordinates outside the primary cell. Treat identity with a nonzero translation as a distinct image.
3. Exclude the same asymmetric unit using identity and zero translation. Define how to handle coincident special-position or alternate sites. Record the cutoff, image operator and translation with each atom pair. State whether counts are directed hits, unique atom pairs or symmetry-unique interfaces.
4. Verify distances using an explicit Cartesian reconstruction, and test that moving the deposited model by a whole unit cell preserves physical hits. Keep any biological assembly interpretation tied to its separate evidence.

The [Gemmi neighbor/contact-search manual](https://gemmi.readthedocs.io/en/latest/analysis.html#neighbor-search) documents contacts spanning multiple cells and configurable special-position, occupancy and duplicate-pair filters. Record those settings when using this engine. Its image index can also represent strict NCS, so preserve whether an image is crystallographic symmetry or NCS before interpreting a packing contact.

## Execution and evidence

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/crystal-packing-contact-review.md)
