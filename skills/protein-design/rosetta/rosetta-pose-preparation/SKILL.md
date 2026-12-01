---
name: rosetta-pose-preparation
description: "Prepare a Rosetta pose input with an explicit PDB-to-pose map, retained chemistry and residue-parameter plan."
---

# Rosetta PDB-to-pose preparation

Chosen biological assembly/chains, alternate-conformer policy, missing residues/atoms, protonation/tautomer and disulfide state, and ligand residue parameter files where required.

1. Review the original PDB/mmCIF without deleting all HETATM records; decide which ions, ligands, waters and modifications belong to the modeled system.
2. Create and save the chain/author-number/insertion-code to pose-index map; account for chain breaks and modeled missing residues.
3. Resolve noncanonical residue types and ligand .params/topology/rotamer resources against the selected Rosetta database.
4. Before relaxation or docking, verify imported sequence, chain boundaries, connectivity and any fixed/resisted sites.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/rosetta-pose-preparation.md) for architecture, release differences, examples and the tested boundary.

Verify the actual imported chemical/sequence state and finite coordinates after any relaxation/export. A standard-amino-acid import cannot establish arbitrary ligand parameterization, missing-residue modeling or PyRosetta capability.

## Additional decision checks

- For rosetta protocol and score interpretation, read [public source metadata](../../../../citations/by-skill/rosetta-pose-preparation.md). Record scorefunction/database, residue parameters, constraints, movable regions, seed and decoy identities.

Return the prepared pose with author-chain/number/insertion→pose-index map, retained component decisions and required residue parameters. Native standard-amino-acid ubiquitin import does not qualify arbitrary ligand/noncanonical chemistry or modeled missing residues.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rosetta-pose-preparation.md)
