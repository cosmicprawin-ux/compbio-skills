---
name: vina-ligand-curation
description: "Inspect a selected small-molecule SDF and verify or export Meeko PDBQT for Vina when chemical identity, formal charge, stereochemistry or source coordinates must be preserved."
---

# Curate a ligand for Vina

Preserve the submitted SDF and its digest. Establish the intended record, component, protonation/tautomer and stereochemical form from supplied chemistry or an authoritative reference. Reference-backed comparison and self-consistency are distinct: comparing a file to itself cannot establish that its microstate is scientifically intended.

Before conversion, inspect graph connectivity, isotopes, formal charge and stereochemistry against the chosen reference. Do not silently choose among records, strip salts, resolve uncertain stereo or change protonation. Partial atomic charges in PDBQT are not the molecule's formal charge. Return ambiguity, invalid input and unverified identity as distinct outcomes; resolve their causes before handoff.

For a requested Meeko PDBQT export, use a supplied finite 3D conformer and an explicitly selected preparation/charge configuration. Ensure the source already supplies 3D coordinates and all hydrogens as real atoms for the documented Meeko route; that route does not generate either. Inspect hydrogen completion and retain a reversible atom map. Reconstruct and compare molecular identity, then compare every original heavy-atom coordinate against the exported mapping under a declared serialization-rounding allowance. A rounding tolerance is not a physical conformer-quality threshold. No conformer generation or microstate selection is implied by this procedure. Record intentional chemistry/coordinate changes in a separate derived source and recheck that form.

Bind continuation/export to the unchanged inspected source digest. Reopen the output and report identity verification, unchanged-input verification, coordinate-readback scope and source/output hashes separately. An existing PDBQT identity check can reconstruct graph identity without comparing it to original source coordinates; never promote that narrower check to a coordinate-preservation claim. Missing/truncated Meeko mapping requires the source molecule or a documented conversion; names and suffixes cannot recover identity.

An ordinary single-molecule preparation contract does not qualify metal coordination, covalent docking or mixtures. Preserve those representations for specialized review. Successful serialization or identity reconstruction does not establish biological protonation, plausible strain, pose quality or affinity. No Meeko helper, preparation CLI or prior export output is bundled.

## Release-sensitive decision checks

Keep Meeko release, charge_model and the full preparation configuration with each derived PDBQT. Meeko 0.8.0 (2026-08-27) adds NAGL/OpenFF charge support, precomputed-charge handling and preparation/export changes; availability of a new charge route does not establish that it is the default or equivalent to the retained recipe. Recheck graph/atom-map, charge and source-coordinate readback after a version change before claiming any prior implementation-specific qualification still applies. Preserve the source SDF and the prior identity-preserving export evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/vina-ligand-curation.md)
