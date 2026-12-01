---
name: membrane-protein-orientation-intake
description: "Use when choosing a membrane protein coordinate frame, leaflet composition and molecular representation before bilayer construction."
---

# Membrane protein orientation and composition intake

Record protein construct/assembly, transmembrane segments, missing residues, retained cofactors/ligands, termini, protonation and covalent modifications. Bind residue mapping, coordinate units and the orientation source to the exact structure. A translated/centered protein is not automatically oriented correctly in a membrane.

Declare whether the model is atomistic or coarse-grained. Choose lipid species, leaflet composition, temperature, pH/ion assumptions and membrane shape based on the biological question. A symmetric POPC bilayer is a controlled model, not a universal cellular membrane. Record omitted components and the reason for simplification.

For a prescribed frame, state the membrane normal, core/helix residue selection, center and extracellular/cytoplasmic direction. Unwrap the selected connected segment before measuring tilt. Distinguish a directed angle from an unsigned helix tilt; an endpoint vector, PCA axis and oligomer orientation are different definitions. Keep insertion depth and tilt separate.

Use a supported experimental/curated orientation when available, or document a modeling assumption. Multi-pass proteins and irregular or curved membranes require a more complete definition than one helix endpoint. Preserve the transform and verify rigidity, atom mapping and periodic geometry. An unavailable orientation-database page cannot provide an orientation annotation.

The local positive illustrative case is an official synthetic KALP23 tutorial helix. Its core was deliberately aligned to Z before construction; this validates a coordinate transformation, not biological orientation prediction. Keep original residue numbering and explicit secondary-structure/capping assumptions.

Read [public source metadata](../../../../citations/by-skill/membrane-protein-orientation-intake.md) for version-specific interpretation and evidence limits.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/membrane-protein-orientation-intake.md)
