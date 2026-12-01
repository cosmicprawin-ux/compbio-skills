---
name: joint-sequence-structure-contracts
description: "Audit compatibility among discrete amino-acid sequences, continuous protein geometry, fixed-site masks and identity mappings in protein co-design and sequence-conditioned generation."
---

Use this when coupling sequence design and structural generation or inspecting a multimodal protein model. First distinguish p(structure|sequence), p(sequence|structure), alternating two-model pipelines and a learned joint p(sequence,structure). These are different contracts.

1. Declare an alphabet and index order, padding/mask/unknown tokens, chain order, polymer connectivity, residue IDs/insertion codes and missing residues/atoms. Never interpret arbitrary token IDs as Euclidean amino-acid coordinates.
2. Declare each modality’s corruption path, prediction target, schedule and sampling update. Keep integer residue tokens separate from rotations, translations and torsions; apply a consistent identity permutation across every tensor and mask.
3. Separate fixed-sequence and fixed-geometry masks. Carry motif identities through length changes, sequence sampling, side-chain reconstruction and refolding; reject silent renumbering or treating absent coordinates as zeros.
4. Validate endpoint token support, matching residue counts, finite coordinates, units and preserved fixed sites. Validate full chemistry separately after atom reconstruction. Read [model and tensor boundaries](../../../../references/guide-78744be5a2e07b38.md).
5. Report the probabilistic direction modeled, data sources/labels, identity map, shapes, units, masks and checks; mark joint statistical/functional compatibility untested unless an actual model and evaluation establish it.

A deliberately minimal C-alpha/20-token representation contract must declare those limitations explicitly. It cannot establish support for other alphabets, noncanonical residues, glycans, arbitrary all-atom chemistry or a learned multimodal generator.

Validate mask shape and boolean dtype before indexing coordinates or converting counts. Reject invalid masks without fabricating a fixed-site count; on valid masks compare fixed coordinates/tokens against the declared source identity. A structured rejection is distinct from native model execution.

## Practical contract and result

A general state can carry ids[N], sequence[N], xyz[N,A,3], observed_atom_mask[N,A], polymer links and optional rotations. The retained helper instead accepts only xyz[N,3], integer endpoint tokens 0..19 in a declared alphabet, boolean fixed[N], Angstrom coordinates and optional same-frame references. A categorical intermediate mask token is not a canonical designed residue. Preserve the repaired structured-invalid behavior and fixed_count=null for invalid masks; do not fall back to the older helper that could index with invalid masks.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/joint-sequence-structure-contracts.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/joint-sequence-structure-contracts.md)
