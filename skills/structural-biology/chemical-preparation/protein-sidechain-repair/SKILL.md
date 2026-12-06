---
name: protein-sidechain-repair
description: "Rebuild missing standard protein sidechain heavy atoms while preserving observed identities and coordinates, with repaired-atom masks and export checks."
---

# Protein Sidechain Repair

## Intake and permitted changes

Separate absent sidechain atoms from an entire residue, backbone break, terminal chemistry or nonstandard component. Keep chain IDs, residue numbers/insertion codes, chemical identities and observed atom coordinates. Resolve alternate conformers upstream. Preserve non-target ligands/cofactors; the tested protein-only case does not validate their repair.

Use the original structure plus a declared expected atom inventory. A complete paired reference is available in the masked regression test; a real missing-atom case instead needs a residue/template inventory and explicit modeled-atom provenance. Do not treat generated coordinates as experimental observations.

## Tested PDBFixer route

Pin compatible PDBFixer/OpenMM versions and the execution platform through the tested runtime profile; retain the chemical and coordinate-preservation checks below.

The masked1UBQ ubiquitin illustrative case removes GLN2 OE1 and LYS6 NZ. Use findMissingResidues, findNonstandardResidues and findMissingAtoms to inspect the proposed changes before addMissingAtoms(seed=2784). In the inspected PDBFixer1.12 implementation, missingAtoms values are template Atom objects, so record their .name fields; missingTerminals values are atom-name strings.

After inspection, clear missingResidues for this sidechain-only route: addMissingAtoms also inserts any residues still scheduled there. Reject unexpected terminal additions rather than silently expanding the repair scope.

Do not call blanket residue conversion, heterogen removal or long-gap insertion for this sidechain-only profile. Stop on unsupported chemistry or a backbone/residue gap. Those operations need a separately justified method and validation.

Export repaired heavy atoms with keepIds=True. Then, as a separate documented stage, the test adds hydrogens at pH7 and checks Amber 14/TIP3P template coverage plus finite static OpenMM Reference energy. This does not validate protonation choices or establish an equilibrated system.

## Independent checks and evidence

a separately chosen implementation checks unique finite heavy-atom keys, stable residue identity/numbering/insertion codes, unchanged observed coordinates within PDB precision and complete expected output. It reports every rebuilt atom and its deviation from the held-out reference, without making that deviation a general accuracy guarantee.

Known terminal OE1–CD and NZ–CE bond lengths are checked for the test; other repairs need appropriate bond/template checks.

Preserve the explicit missing/rebuilt atom list, software versions, seed, template/charge assumptions and export hashes. The regression controls reject entire-residue gaps, missing backbone, moved observed atoms, duplicate identities and incomplete exports. Sequence numbering preservation is enforced here; broad insertion-code/alternate-location behavior requires matching illustrative case before claiming coverage.

A finite force-field energy confirms numerical compatibility only. Review local clashes, stereochemistry and context before using repaired structures for docking or MD; long-loop modeling and conformational accuracy remain untested.

Bind repair scope to the actual residue/atom map and inspect chemical/coordinate changes. Side-chain completion is not loop/backbone repair, protonation validation or general conformational accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-sidechain-repair.md)
