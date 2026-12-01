---
name: gromacs-system-preparation
description: "Prepare and audit a protein coordinate and topology pair using GROMACS force-field templates, periodic solvent, ions, and resolved includes."
---

# Prepare a GROMACS system

1. Confirm the chain, residue naming, terminal state, protonation, cofactors and missing atoms in the source. Choose an explicit compatible force field, water model and ligand parameter set. Review any proposed removal of a non-polymer component before building.
2. For supported protein residues, use gmx pdb2gmx to create an ordered coordinate and topology pair. Review the terminal and protonation choices, generated restraints and local includes. Supply separate validated parameters for any retained components outside the selected templates.
3. Define the box with the chosen geometry and clearance, solvate and update [ molecules ]. If adding ions, build the ion-replacement TPR with the proper include tree and replace only the selected solvent group with gmx genion. Keep the resulting coordinate file and molecule counts together. In GROMACS 2025.1, genion -conc computes added salt from the input TPR volume and ignores existing ions; -neutral adds neutralizing ions on top. Account for retained/pre-existing ions and report the resulting composition rather than equating the option value with the final ionic environment.
4. Run gmx grompp with the matching coordinates, topology, complete include tree and intended stage MDP. Preserve its log and expanded topology or processed MDP where appropriate. Resolve warnings by checking their cause. Record composition, atom order, charge, box and force-field identities.

## Decisions carried into this core

Inventory every retained protein, ligand, cofactor, covalent link, solvent and ion component before topology generation. Preserve a source-to-prepared atom map and reconcile removals; a successful grompp cannot recover chemistry discarded upstream. Check complete bonded/nonbonded parameter coverage, charge and order rather than promoting a parser or template success to general complex preparation.

GROMACS2025.1 clean single-chain 1PGA preparation/TPR; arbitrary mixed-component chemistry and parameters remain separate checks.

## Version and method applicability through 2026-11-29

GROMACS 2026 adds ff14SB/ff19SB ports; its major notes still label these ports validation-pending. For AMBER19SB use its OPC/OPC3 and matching-ion convention and verify the actual per-residue CMAP terms. pdb2gmx -rtpres now defaults to auto and may rename residues to the chosen residue type for CMAP assignment: retain the source-to-prepared residue/atom map. An older validated conversion remains a reproducibility branch; a matching force-field name does not prove equivalent parameters or broad physical validation. See [official 2026 features](https://manual.gromacs.org/documentation/2026.4/release-notes/2026/major/features.html).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-system-preparation.md)
