---
name: gromacs-minimization
description: "Set up or verify a GROMACS energy minimization and distinguish a force-converged result from a step- or precision-limited stop."
---

# Minimize a GROMACS system

1. Validate the prepared coordinate, topology, include tree and optional restraints. Select a supported minimizer in its own MDP. Document the target maximum force emtol in kJ mol⁻¹ nm⁻¹, step limit, step size and any restraint or constraint choices.
2. Build a dedicated TPR with gmx grompp. Run gmx mdrun in a distinct directory or with an isolated prefix. Retain the effective MDP, log, final coordinates and EDR if written.
3. Read the native stop message, terminal maximum force, potential energy, affected atom and warnings. A lower energy alone establishes energy reduction. Classify force convergence by the requested threshold and the actual stop reason.
4. Match the output coordinates to the original topology and check the periodic box, atom counts and readable finite coordinates. Record any clashes, force outliers or restraint issues before preparing a new dynamics stage.

GROMACS 2025.1 clean-protein native minimization illustrative case; other minimizers and stopping conditions require version-matched interpretation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-minimization.md)
