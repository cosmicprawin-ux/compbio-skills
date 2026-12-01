---
name: trajectory-hydrogen-bonds-water-bridges
description: "Review trajectory hydrogen bonds and water-mediated residue contacts with explicit donor bonds, distance and angle cutoffs, periodic geometry, and frame occupancy."
---

# Measure hydrogen bonds and water bridges

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Match the producing topology with its trajectory. Define donors with actual bonded hydrogens, acceptors, solvent identity, and any terminal or side-chain exclusions. State the distance endpoints and angle triplet, including units and thresholds.
2. Apply periodic distances and angles with each frame's unit cell. In CPPTRAJ hbond, imaging is off by default; request image explicitly when periodic geometry is intended. A candidate bond must satisfy both criteria. Compare a native geometry program with an independent check using the same selections, and exercise a cross-boundary angle control.
3. Define a water bridge per frame using the same water molecule's accepted or donated hydrogen bonds to distinct solute residues. Keep the bridging water count separate from the number of unique residue pairs. Count each residue pair at most once per frame even if multiple waters bridge it.
4. Divide pair-frame counts by eligible frames for occupancy, preserve time alignment and note correlation and finite-sample limits. Document missing hydrogens, ambiguous protonation, or unsupported cell geometry explicitly.

[CPPTRAJ hydrogen bond and bridge documentation](https://amberhub.chpc.utah.edu/hbond/)

## Additional decision checks

- For hydration dynamics and residence definitions, read [public source metadata](../../../../citations/by-skill/trajectory-hydrogen-bonds-water-bridges.md). Define oxygen-distance occupancy, whole-water residue proximity, identity-resolved residence and grid thermodynamics separately.

These checks preserve the original native/evidence scope.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-hydrogen-bonds-water-bridges.md)
