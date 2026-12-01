---
name: backbone-sequence-constraint-validation
description: "Use after sequence design to verify identities and fixed positions on a declared scaffold."
---

# Validate backbone-to-sequence fixed constraints

## Decision procedure

Bind the backbone hash, chain/position map, checkpoint, seed and fixed motif before sequence sampling. Record whether positions are global, chain-local or tool-internal and whether they are zero- or one-based. Convert explicitly; do not infer the map from total length.

For the pinned ProteinMPNN implementation, fixed-position lists are one-based offsets into each parsed chain sequence. The native parser can retain numbering gaps as unknown sequence entries and orders insertion codes within a residue number, so an author residue number is not automatically a design offset. Export and verify the author-chain/residue/insertion-code to parsed-chain-offset map before making the fixed-position JSON. See [native parsing and masking code](https://github.com/dauparas/ProteinMPNN/blob/8907e6671bfbfc92303b5f79c4b5e6ce47cdef57/protein_mpnn_utils.py).

Reopen generated sequences, verify supported alphabet and length, and compare every fixed position with the declared reference. Keep design/sample IDs and all rejects. The narrow string-comparison contract below covers contiguous one-chain one-based sequence constraints. Fixed atom geometry and discontinuous chain numbering need their own mappings and checks.

Fixed-site sequence constraints are different from self-consistency. Refold under a separately controlled protocol and compare correct motif/whole-backbone maps; function, affinity and developability require separate evidence.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://github.com/dauparas/ProteinMPNN](https://github.com/dauparas/ProteinMPNN)

Source instructions, data, model weights and scientific evidence retain their own rights and validation boundaries.

## Practical contract and result

For a canonical one-chain comparison, both strings use the 20 canonical residues and have the same nonzero length. Fixed positions are unique integers from 1 through reference length. Report the checked length, one-based fixed positions and any identity mismatch or invalid position. Select and verify an implementation separately. For other alphabets, discontinuous chain maps or atom constraints, declare the adapted input and mapping contract before applying the check.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/backbone-sequence-constraint-validation.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/backbone-sequence-constraint-validation.md)
