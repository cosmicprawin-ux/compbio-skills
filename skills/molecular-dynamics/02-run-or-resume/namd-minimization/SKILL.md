---
name: namd-minimization
description: "Set up and check a NAMD minimization from a matched PSF/PDB, parameters and boundary settings."
---

# Minimize a prepared NAMD system

1. Read the NAMD configuration with its matching engine manual. Confirm the prepared PSF, ordered coordinates, parameter list, exclusions, distance/PME settings and boundary parameters. State any fixed atoms or positional restraints and the referenced atom selections.
2. Use the version-appropriate minimize command and preserve the intended count and output settings. Keep this stage separate from dynamics for file lineage. When reading a compound tutorial deck, identify the transition from minimize to velocity initialization and run.
3. Inspect the native minimization messages and energy record and preserve the result coordinates. Check compatibility with the PSF, finite values, cell handling and any unusually high terms or residual forces. A completed command count describes what ran. Use system-specific convergence evidence when the scientific decision requires it.

Separate minimization from subsequent dynamics. Require its actual input state, force field, convergence/output and geometry checks; a compound run deck is not a standalone minimization result.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/namd-minimization.md)
