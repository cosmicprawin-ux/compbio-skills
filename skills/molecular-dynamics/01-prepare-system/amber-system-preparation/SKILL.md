---
name: amber-system-preparation
description: "Build and verify an Amber topology and periodic coordinate pair with LEaP for a small explicit-solvent protein preparation check."
---

# Amber system preparation

1. Record the solute identity, chosen residue templates, termini or caps, expected charge, protein force field, and water model. For the capped-alanine illustrative case use ACE–ALA–NME, ff14SB and TIP3P.
2. In LEaP, source the chosen protein and water parameter files and load or construct the reviewed solute with its matching templates. Set explicit solvent geometry/clearance and an ion-placement policy compatible with retained waters and the intended concentration. Run check on the resulting UNIT and inspect missing parameters and close contacts; saveAmberParm writes the topology and coordinate pair. Preserve the full LEaP input/output and distinguish any dry intermediate from the periodic pair.
3. Reopen the written topology and coordinate pair with a reader and confirm matching atom counts, solute and solvent composition, finite coordinates, total charge, and the periodic cell. Expected atom count is a useful control. For an arbitrary equal-count pair, use a shared creation receipt or inspect atom order to establish correspondence.
4. Record preparation results before choosing any relaxation or production settings.

## Decisions carried into this core

Build a component inventory before choosing templates: exact protonation/tautomer and covalent states, ligands, cofactors, termini, ions and waters. Preserve the source-to-topology atom map and resolve missing template/parameter warnings. Reconcile removed HETATM components before calling the original complex prepared; a clean LEaP exit alone does not establish the intended composition, bonded coverage or chemistry.

A standard capped amino-acid/water preparation check cannot qualify arbitrary charged ligands, metal sites, covalent chemistry or complete complexes. Verify each component and parameter context separately.

## Version and method applicability through 2026-11-29

Keep the capped ff14SB/TIP3P illustrative case as its original validated setup. The official Amber model guidance pairs ff19SB with OPC and ff14SB with TIP3P; changing either model changes the physical protocol rather than upgrading the same illustrative case. [AmberTools26](https://ambermd.org/AmberTools.php) was released April 30, 2026 and includes GAFF2/preparation changes. Record the actual LEaP scripts, parameter-file revisions and charge model before reusing a topology; release availability is not a new native or accuracy qualification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-system-preparation.md)
