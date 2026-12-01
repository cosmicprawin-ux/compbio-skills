---
name: small-molecule-pose-qa
description: "Verify atom identity, receptor-frame alignment, and heavy-atom RMSD for an existing small-molecule pose against an experimental reference."
---

# Small-molecule pose QA

1. Record the structure entry, model, receptor chain, and ligand component, chain, residue number, and conformer. Resolve label and author chain IDs explicitly. Record nearby metals and occupancies if relevant.
2. Confirm the two ligands have the same chemical identity and a defensible one-to-one heavy-atom mapping. For identically named archive atoms, join by unique name and verify element identity. If names differ or symmetry makes the mapping ambiguous, establish an explicit chemistry-based correspondence before reporting an RMSD.
3. Confirm a common receptor frame. If the receptors must be aligned, record the receptor atom selection and apply the same transform to the associated ligand. Compute heavy-atom RMSD in that frame and report the number of mapped atoms and units. Treat the result as a measure of pose geometry.

## Applicable decision details

Apply a receptor-derived transform to the associated ligand, then compare the mapped ligand coordinates in that receptor frame; an independent ligand best fit answers a different geometry question. Keep exact isotope/charge/protonation/stereo preservation separate from normalized chemical QA and report intramolecular plausibility and receptor/cofactor clashes separately from RMSD. A low receptor-frame RMSD alone establishes neither a correct microstate nor experimental binding. Preserve all evaluated poses/ranks when reviewing a generated set, rather than selecting only a successful-looking pose.

Use a declared receptor frame and approved chemical atom map, including explicit symmetry alternatives. Name/element/order agreement and rigid-transform controls do not establish pose accuracy or justify an assumed map.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/small-molecule-pose-qa.md)
