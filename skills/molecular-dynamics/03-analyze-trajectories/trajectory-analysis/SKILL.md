---
name: trajectory-analysis
description: "Check a molecular trajectory against its producing topology, validate periodic imaging, and measure fitted RMSD. Use for PSF/DCD pairing, archived NAMD trajectories and periodic-cell checks."
---

# Trajectory analysis

1. Identify the actual producing topology and trajectory. Check the atom count and archive provenance, then use a matching labeled structure to cross-check atom order when one is available. Obtain frame times from the producing log or validated trajectory metadata.
2. Read the unit cell for each frame and inspect bonded geometry before choosing a periodic imaging method. Repair genuinely split molecules before molecule-wise imaging. Center and image the selected solute and solvent, then check the resulting coordinates and cell rather than relying on the tool exit status.
3. State which atoms are fitted, measured, and referenced. Keep the RMSD calculation separate from the imaged trajectory export so the fit leaves the exported coordinates in their imaged frame.
4. Report frame count, units, fit selection, reference frame, and geometry and topology controls.

## Decisions carried into this core

Inspect file metadata/header, declared atom/frame counts, requested range and an estimated working-memory footprint before opening a large trajectory. Use bounded/chunked reads when needed, while preserving the same atom mapping and physical timebase. The archived CPPTRAJ DCD shape interpretation is supported by the orthorhombic illustrative case's actual cell records; it is not a universal DCD-reader option or proof that other triclinic/imaging conventions agree.

Ten short orthorhombic UIUC ubiquitin frames with CPPTRAJ6.24.0 imaging/RMSD controls; not generic DCD-cell or sampling qualification.

## Version and method applicability through 2026-11-29

When changing to MDAnalysis, inspect its [2.11.0 release](https://github.com/MDAnalysis/mdanalysis/releases/tag/package-2.11.0) for conditional TPR position/velocity unit, triclinic cutoff-search, parallel RDF/GNM and DSSP periodic-H-bond fixes. Bind the actual reader and analysis backend to the result; these fixes do not invalidate unrelated CPPTRAJ illustrative case or guarantee imported atom identities. Verify known-coordinate units, periodic geometry and serial/parallel agreement where applicable. Preserve the archived reader/version, timebase and its limited DCD-cell qualification when reproducing old results.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-analysis.md)
