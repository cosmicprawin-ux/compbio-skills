---
name: protein-protonation-state-assessment
description: "Use when assigning or reviewing protein protonation, histidine tautomers, termini and ligand-coupled state hypotheses before docking or simulation."
---

# Protein chemical-state assessment

Record the biological construct/assembly, modeled pH and solution context, source structure conditions, missing residues, cofactors, covalent links and ligand state. Preserve source identifiers and insertion codes. Unknown assay conditions remain unknown; crystal pH is not automatically the simulation/assay pH.

Treat a predicted pKa and an assigned microstate as different objects. Compare pH with predicted pKa, uncertainty/coupling indicators and the local chemical environment; retain plausible alternatives near ambiguous states. Histidine net protonation and HID/HIE tautomer orientation are distinct decisions. A pKa calculation does not uniquely choose a neutral tautomer. Ordinary fixed-protonation MD does not repair an incorrect assigned ionization state by sampling sidechain rotamers; any constant-pH treatment needs its own validated protocol.

Use the actual tool's supported components/version and preserve warnings. Protein-only prediction excludes the bound ligand environment and can miss coupled changes. Do not silently remove ligands or metal sites and call the output a validated complex state. PDB2PQR's PQR charges/radii support electrostatics calculations; compatible bonded/nonbonded MD parameters need their own construction.

For unresolved terminal tails, distinguish reconstructing/capping the biological construct from treating observed boundaries as newly charged ends. Record all added hydrogens and the chemical-state/terminal assumptions. Do not infer a dominant solution state solely from chemical-component dictionary charge or a successful minimization.

Return a residue-mapped state table with prediction/hypothesis/experimental evidence types, tool settings, alternatives and unresolved cases.

Read [public source metadata](../../../../citations/by-skill/protein-protonation-state-assessment.md) for source-specific contracts and tested limitations. Use the separate execution profile for runtime and commands.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-protonation-state-assessment.md)
