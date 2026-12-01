---
name: small-molecule-conformer-qc
description: "Generate a bounded 3D conformer set for a checked small molecule and verify the geometry and chemical identity on SDF readback."
---

# Generate and check 3D conformers

1. Start from a single verified chemical form with explicit stereochemistry. Record hydrogen treatment, conformer method, software version, seed and target count. Preserve the original structure and write new coordinates to a separate SDF.
2. Check successful conformer IDs, three-dimensional finite coordinates and the heavy-atom graph. Verify both declared identity and stereochemistry inferred from the actual coordinates where the molecule and library support it.
3. Reopen the SDF, confirm its record count and molecular identity, and keep output digests. Describe derived conformers as generated coordinates. For reference-coordinate comparison, keep the original experimental geometry separate.

## Applicable decision details

For difficult rings, macrocycles or flexible charged compounds, use justified multiple starts and inspect strain, ring geometry and conformer diversity in addition to finite coordinates and stereo. The three seeded glucose conformers are a bounded generator/readback control, not evidence of independent binding modes or general difficult-molecule sampling. Inspect actual coordinate dimensionality and geometry when file metadata conflicts with it; the archived glucose SDF warned of a 2D header despite nonzero Z coordinates.

Inspect coordinate-derived stereochemistry and exact chemical identity for each conformer. Success for one simple state cannot qualify macrocycles, flexible polyamines, bound poses or thermodynamic populations.

## Release-sensitive decision checks

Pin the explicit embedding parameter object and ring-perception policy as well as the RDKit release. RDKit 2026.09.1 introduces beta ETKDGv4 and alternative initial-coordinate selection without making them defaults, and changes the default symmetrized ring algorithm. Treat these as separate optional generation/perception choices; preserve the older validated settings and compare chemistry, failures and conformer geometry before combining editions. RDKit 2026.09.3 is the latest inspected stable tag (2026-11-26); the pre-cutoff master notes already contain a 2027 development heading, which is not a released2027 version.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/small-molecule-conformer-qc.md)
