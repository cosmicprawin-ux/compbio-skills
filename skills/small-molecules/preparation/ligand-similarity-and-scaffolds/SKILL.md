---
name: ligand-similarity-and-scaffolds
description: "Compare small molecules with explicit fingerprint settings, assign Bemis–Murcko scaffold groups, and keep exact chemical identity and repeated poses visible."
---

# Compare ligand similarity and scaffold groups

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Retain the source row or SDF record and record what graph preparation was applied. Compare canonical isomeric graph identifiers and formal charge separately. For true deduplication preserve policy-relevant stereochemistry, charge, isotopes, salt and tautomer decisions.
2. Record the fingerprint family, radius, bit length and chirality setting with the similarity measure. A score of 1 means the fingerprints are identical under those settings. Verify an exact-identity decision against the chemical graph.
3. Calculate separately named scaffold groups, including how acyclic molecules are handled. A shared scaffold can contain stereoisomers and different protonation states. Examine actual nearest-neighbor similarity or other relevant relationships before calling two sets independent.
4. Group conformers and poses under the corresponding exact ligand state without discarding the coordinates or record IDs. Include a stereochemical collision or other meaningful negative control and an atom-order invariance check.

[RDKit Morgan fingerprints](https://www.rdkit.org/docs/source/rdkit.Chem.rdFingerprintGenerator.html), [RDKit Murcko scaffolds](https://www.rdkit.org/docs/source/rdkit.Chem.Scaffolds.MurckoScaffold.html)

## Execution and evidence

## Release-sensitive decision checks

Preserve molecular graphs, atom maps and fingerprint/scaffold settings across RDKit upgrades. The 2026.09.1 release changes the default symmetrized-ring algorithm and ring ordering; it also changes a MolToSmiles combination involving canonical=False and ignoreAtomMapNumbers=True. A changed ring list or serialization is not by itself a changed compound, and identical hashes from differently defined preparation policies do not establish identity. Recheck affected mapping/grouping illustrative case before merging versions; retain prior IDs and their producing version.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-similarity-and-scaffolds.md)
