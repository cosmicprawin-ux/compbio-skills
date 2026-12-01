---
name: trajectory-secondary-structure
description: "Assign and summarize per-residue secondary structure across a protein trajectory using verified topology, units, residue mapping and backbone atom names."
---

# Assign secondary structure across trajectory frames

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Match the trajectory to the producing topology and verify the polymer selection, frame indices and chain-specific residue keys. Image split chains as needed before calculating backbone hydrogen bonds.
2. Check the implementation's required backbone atom names and hydrogen handling. With explicit-hydrogen CPPTRAJ DSSP, derive the amide-H name from the topology and account for prolines, terminal atom aliases and genuinely unobserved backbone atoms. A predominantly unassigned result warrants a check of mapping and input completeness.
3. Save the engine's per-residue, per-frame assignments along with the state legend and residue ordering. Derive occupancy by state and keep the frame denominator. Preserve tool-specific treatment of coils, unassigned residues and boundary cases.
4. Repeat a small analysis after supported reimaging or rigid translation and compare residue assignments. Limit interpretation according to trajectory length, correlations and independent replicas.

## Execution and evidence

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-secondary-structure.md)
