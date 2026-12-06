---
name: ligand-forcefield-coverage
description: "Diagnose whether an explicit OpenMM force-field XML set contains a matching template for a ligand residue topology."
---

# Ligand force-field coverage

- Confirm the ligand CCD entry or supplied chemical record, connectivity, explicit hydrogens, stereochemistry and protonation. Check the actual topology graph to be used by the force field.
- Load the exact XML set. Use OpenMM getUnmatchedResidues on the intended topology, then test createSystem when appropriate. Include a residue known to match as a control.
- When a template is absent, report the component and parameter files. Review any suggested near match as a diagnostic. Select a chemically appropriate parameter source before attempting simulation and repeat the coverage check on the resulting topology.

## Applicable decision details

Interpret an unmatched residue only within the exact XML/template set and supplied topology graph; it is not proof that no appropriate ligand parameterization exists. Bind any chosen alternative parameter family to the approved graph, formal charge, atom map, charge model, tool version and export format, then repeat coverage and charge checks.

A successful createSystem establishes numerical/template coverage rather than transferable physical accuracy. If conversion loses formal charge, retain the failed naive export; restoration needs an approved mapped chemical reference and a separately labeled derivative.

OpenMM 8.3.1 amber14-all.xml/TIP3P GLC-unmatched and matched-water controls; limited template coverage diagnostic, not force-field accuracy or global parameter absence.

## Release-sensitive decision checks

For an OpenFF route, pin the exact offxml, charge model/version and solvent/ion compatibility as part of chemical preparation. Sage 2.3.0 (2026-01 release) introduces AshGC charges with refitted nonbonded and valence parameters; do not silently substitute a historical AM1-BCC recipe or assume a Toolkit/package update selects the same force field.

The 2026.11 force-field package contains Rosemary 3.0.0-rc1 with OPC3/compatible ion parameters; a stable package tag does not make that embedded force field a final release. Keep it an explicitly identified release-candidate alternative pending task-specific validation, and preserve earlier matched parameterizations.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-forcefield-coverage.md)
