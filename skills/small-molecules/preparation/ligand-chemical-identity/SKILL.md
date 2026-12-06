---
name: ligand-chemical-identity
description: "Audit exact ligand graph, charge, isotopes and stereochemistry, and distinguish state preservation from chemical standardization before handoff."
---

# Audit small-molecule chemical identity

1. Retain the original file, record identifier, and any authoritative CCD, SDF or isomeric SMILES reference. Parse each record and report errors and disconnected fragments.
2. Compare graph identity, isotopes, formal charge and stereochemistry separately. Use an isomeric identity comparison and check for unassigned centers. Take matched atom counts as a preliminary check.
3. If a fragment, protonation state or stereoisomer choice affects the intended identity, ask which form to carry forward. Pin the selected record and source digest before exporting or handing it to conformer generation, docking preparation or MD parameter review.

## Paper-grounded decision extension

- **SC-C1**: Preserve deposited and standardized states separately; audit charge, components, bond orders, isotope and defined/undefined stereo after normalization. Treat a canonical tautomer as a representation policy, not a bound-state or pH assignment. PubChem2018 algorithms are a documented normalization system, not current defaults of every toolkit or a solution-state population model.
- **SC-C2**: Compare explicit pre/post state representations under the same toolkit policy; keep standard InChI for its declared equivalence class, not as the sole detector of normalization changes. Exact-state versus normalized equality is task-dependent; distinct strings alone do not prove distinct chemistry without toolkit parsing.
- **SC-D1**: Report chemical consistency, intramolecular plausibility, receptor/cofactor clashes and reference-pose recovery separately. Preserve an exact-state audit in addition to PoseBusters-normalized chemical checks. The paper normalizes charge/protonation and removes isotopes for one chemical comparison; its pass is not an exact-state or experimental-binding certificate.

Source-located scientific decisions and exact version limits are retained in the provenance reference.

## Applicable decision details

Keep intentional salts, mixtures, isotope labels, metals and covalent attachments in the identity ledger. Multiple components are valid chemical input; choose or remove a parent/counterion only for an explicit downstream representation policy, preserving the original. A ligand-only PDB cannot determine all bond orders/formal charges.

Preserve coordination/nonstandard bond annotations explicitly: the PubChem2018 comparison notes that its SMILES generation ignores nonstandard bonds, so apparent string equality can conceal different metal coordination records.

GLC/BGC exact stereo/fragment controls plus bounded PubChem/PoseBusters state-policy decisions; normalized identity is not universal exact-state or biological microstate equivalence.

## Release-sensitive decision checks

Bind a serialized canonical identifier to its toolkit release, preparation options and atom-map policy. RDKit 2026.09.1 changes a noncanonical MolToSmiles atom-map behavior and ring perception/ordering; compare the approved graph, isotopes, stereochemistry and charge directly before declaring a chemical change from a new string or ring index. Preserve old identifiers and raw records when migrating.

This is separate from PubChem field-name or server-standardization policies.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-chemical-identity.md)
