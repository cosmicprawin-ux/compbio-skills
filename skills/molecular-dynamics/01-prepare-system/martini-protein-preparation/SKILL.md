---
name: martini-protein-preparation
description: "Prepare pinned Martini mapping and review connection artifacts without blindly transferring Martini2 findings."
---

# Prepare pinned Martini mapping and review connection artifacts without blindly transferring Martini2 findings.

Retain pinned martini3001/compatible interaction identities, secondary-structure provenance, elastic-network assumptions, topology-coordinate mapping and wrong-length/identity rejection. Dry preprocessing is separate from solvated/membrane production.

Before association/partitioning/phase interpretation inspect bead-size cross interactions and actual bonded-distance distributions. Short bonds or weak springs can change effective interaction-site density despite fragment calibration (MC-C01).

The artifact study concerns Martini2-era models. Record the current release and test applicability before any repair; do not copy paper force constants into Martini3 or claim all Martini3 association invalid. Correct bead mapping does not validate interaction physics.

Return model/secondary-structure/network provenance and separate mapping/native acceptance from physical validation. Original 76-residue/166-bead counts remain illustrative case details.

## Mapping and native handoff

Prepare a curated complete chain with stable residue IDs/insertion codes, termini and chemical state. Record secondary-structure provenance explicitly: the 76-residue ubiquitin illustrative case used matching deposited 1UBQ HELIX/SHEET records, including its 3–10 helix, rather than a new DSSP run or an all-coil guess. For another chain use a supported DSSP route or a justified explicit assignment. Record elastic-network assumptions and choose them for the scientific task.

Pin both martinize2/VerMoUTH mapping definitions and compatible interaction parameters. The accepted protein-only profile used VerMoUTH 0.15.0, martini3001 and the recorded Martini 3.0.0 nonbonded-file commit. Keep the original generated topology with its martini.itp placeholder; make a separate prepared topology with the resolved pinned include.

Use martinize2 -f/-x/-o/-ff/-ss and the explicitly chosen -elastic setting. Reopen ITP and CG coordinates: one BB per source residue; matching residue/atom identities, bead order, finite coordinates, charge and valid bonded indices. The unchanged audit helper takes --source, --cg, --itp and --ss. Its independent mass-weighted-center checks cover two standard BB examples, not every sidechain mapping or a complete atom-to-bead export.

Require actual source-to-bead/secondary-structure/topology identity and compatible preprocessing without blanket maxwarn. Finite dry minimization is not solvation, membrane insertion, equilibration, backmapping or physical accuracy. Keep VerMoUTH0.15.0/martini3001 applicability distinct from Martini2-specific findings; verify the selected release and model.

For the versioned detailed native recipe and illustrative case controls, use [native procedure](../../../../references/guide-102d567330132194.md). Its runtime values retain their historical scope.

## Version and method applicability through 2026-11-29

Keep all included Martini protein, lipid, water and interaction files in a compatible family; the official FAQ rejects mixing Martini 2.x and 3.x. Its fixed-secondary-structure and coarse-grained-time limitations remain relevant. For disordered regions, [Martini3-IDP (2025)](https://doi.org/10.1038/s41467-025-58199-2) is an optional bonded-parameter alternative with selected ensemble/interaction evidence, not an automatic replacement for the pinned folded-protein mapping illustrative case or a universal rescaling rule. Test independent observables and the intended biomolecular interactions before changing parameters; mapping success alone does not validate physical ensembles.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/martini-protein-preparation.md)
