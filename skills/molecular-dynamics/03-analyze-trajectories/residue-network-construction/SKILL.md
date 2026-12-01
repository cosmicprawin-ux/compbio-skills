---
name: residue-network-construction
description: "Use when deriving residue-level contact or correlation networks from matched molecular-dynamics topology and trajectory data."
---

# Build mapped residue communication networks

Require the producing topology/trajectory identity, atom order, saved-frame spacing, periodic cells, residue mappings and node definition. A residue key includes chain/segment, author residue number, insertion code and residue name; preserve atom-level provenance for representative atoms. An unannotated residue number alone is insufficient across chains or insertions. Do not interpret a protein-protein interaction graph as a residue communication network.

Make molecules whole under the actual cell geometry before extracting coordinates. For Cartesian displacement correlations, declare alignment selection/reference and whether global or domain motion is removed. An alignment can remove a biological motion; compare a justified alternative or an invariant descriptor. Do not use orthorhombic minimum-image arithmetic for an unsupported triclinic box.

Choose the descriptor deliberately: contact occupancy, normalized Cartesian displacement covariance, dihedral dependence, mutual information or energy correlations encode different relationships. State atom/residue aggregation, units, neighbor exclusion, contact cutoff, persistence filter and signed versus absolute correlations. Bind neighbor exclusion to biological sequence positions or a declared ordinal policy. If an implementation uses node-order separation on a complete single-chain illustrative case; a gapped/inserted chain needs explicit sequence-position mapping before that policy is reused. Zero-variance motion has undefined correlation; do not silently label it uncorrelated. Tiny samples do not justify a stable MI estimate.

For path analysis, distinguish coupling strength from graph distance. Stronger coupling must not become a longer path merely by passing strength directly as a distance. The tested helper uses negative-log absolute correlation with a declared positive floor for exact unity; sign is retained separately and anti-correlation is not positive cooperation. This convention is a modeling choice, not a physical free-energy barrier. Record floating-point weighted-centrality caveats and treatment of zero-strength edges and disconnected nodes.

Return a node map, edge table with descriptor definitions, preparation receipt, graph connectivity and parameter sensitivity. A path is a statistical network path, not a time-resolved signal trajectory or causal mechanism. Native CPPTRAJ/NumPy/NetworkX checks are distinct from unexecuted AlloViz/CARDS/dynetan workflows.

## Evidence and implementation scope

Read [public source metadata](../../../../citations/by-skill/residue-network-construction.md) for the captured methods and limits. Use the separate execution and site profiles for tested commands and runtime; this scientific procedure does not select a cluster environment.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/residue-network-construction.md)
