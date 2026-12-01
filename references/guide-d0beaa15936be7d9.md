<!-- Authored procedural guidance; cited sources retain their own rights. -->

---
name: membrane-protein-bilayer-construction
description: Use when assembling an explicit protein-in-bilayer model and checking topology, component counts, ion balance and force-field compatibility.
---

# Construct and audit a membrane-protein system

Start from a prepared protein model with approved mapping, chemical state and orientation. For coarse-graining, retain the mapping method, force-field release and secondary-structure/elastic-network assumptions. A membrane builder does not repair or parameterize an arbitrary protein, ligand or cofactor.

Pin the builder commit and each interaction, lipid, solvent, ion and protein parameter release. Check compatibility using the actual versioned definitions, rather than a shared family name alone. Mixing Martini2/3 or atomistic/CG parameters needs a separately validated method. Added biases, custom lipid templates and overrides change the model and require provenance.

Construct the requested box, leaflet populations, protein placement and solvent/ion composition with a recorded random seed where supported. Treat the generated topology as a template. Verify all includes and molecule names, atom/bead counts and order against the coordinates, expected charge and ion balance. Ion renaming must match both coordinate and topology identities. Never discard unsupported components merely to make preprocessing succeed.

Reopen the native processed topology and written coordinates. Independently reconstruct declared molecule boundaries, residue-name/index mappings, atom-name order and partial-charge sums; inspect overlaps and leaflet/headgroup geometry. Support three-field and nine-field orthogonal GRO cells explicitly; a triclinic box needs its actual full matrix, not truncated diagonal geometry. Keep coordinate units explicit.

Check bead/atom order, expected molecule populations and counterion balance against producing lineage. A GRO record alone does not supply a bond graph or explicit molecule type; template boundaries/residue labels are not independent chemical identity. Declare any allowed ion-name alias and verify both coordinate/topology mapping.

These counts are illustrative case-specific and establish preparation mechanics only; they do not validate a full receptor, novel lipid force field, membrane insertion or physiological composition.

Read [source and validation notes](../citations/by-skill/membrane-protein-bilayer-construction.md) for version-specific interpretation and evidence limits.
