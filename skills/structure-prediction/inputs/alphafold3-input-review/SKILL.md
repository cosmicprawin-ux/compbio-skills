---
name: alphafold3-input-review
description: "Review AlphaFold 3 input dialect, entities, sequence provenance and apo or holo intent before prediction."
---

# Review AlphaFold 3 inputs

1. Identify the local AlphaFold 3 JSON dialect and supported version. Read the exact sequence, unique entity IDs and seeds, and keep a separate record of the intended apo or holo composition.
2. Verify each protein against the approved sequence record. For each ligand or ion, check the intended chemical component and the identity representation. Reconcile the apo and holo inventories explicitly, including cofactors kept in both states.
3. Record the source and exact chain matching of any supplied alignment or template. In the documented local dialect, null or omitted paired and unpaired MSAs request automatic generation, while both empty strings request no external alignment information. The two MSA fields must be supplied consistently. An empty template list disables template search, while omission requests the pipeline search. Template query/template indices are zero-based polymer-sequence indices, including unresolved residues, rather than observed-atom offsets. Check these meanings against the producing version before reusing inputs. Apply the version-specific schema and report the exact entity or field when it disagrees.

[Native input field semantics](https://github.com/google-deepmind/alphafold3/blob/main/docs/input.md#multiple-sequence-alignment) must be checked alongside the pinned parser when versions differ.

For covalently linked sugars, inspect the actual product graph and leaving atoms. The [pinned known-issues manual](https://github.com/google-deepmind/alphafold3/blob/ca7b2a3ba5584df8b334b824acb8d3b2c326e652/docs/known_issues.md#linked-ketoses-keep-their-leaving-atom) reports incorrect O1/O2 removal for linked ketoses, which can leave an invalid anomeric carbon. Follow a version-checked explicit component representation and verify output connectivity before accepting such a result. A parsed bondedAtomPairs entry alone does not establish chemically valid output.

## Related execution and review

[Full model workflow](../../predictors/alphafold3-prediction-workflow/SKILL.md) records environment, preprocessing, execution, output and evidence boundaries beyond this input check.

## Additional decision checks

- For broader input chemistry/stoichiometry and output pairing, read [public source metadata](../../../../citations/by-skill/alphafold3-input-review.md). Bind input constructs, copies, ligand states and ions to actual output components using tool-specific chain/token/atom mappings.

Return the reviewed JSON digest, per-entity composition/sequence checks, MSA/template field semantics and exact unresolved fields. Earlier CDK2 JSONv1 schema checks and empty-alignment runtime smoke are separate evidence: deliberately empty inputs do not establish a standard accuracy protocol.

## Release-sensitive decision checks

Resolve the supported JSON dialect/version against the producing parser, not a copied example. The archived input manual has stale prose saying versions1–2 or1–3, while its version list and same-commit parser support1–4; version 4 adds entity descriptions. The manual describes when external MSA/template paths and userCCDPath were introduced; check the producing parser and actual paths rather than assuming each field has a separately enforced version gate. Preserve older valid JSONv1 inputs and omitted-versus-empty semantics; do not rewrite an archived input merely to adopt the newest schema.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/alphafold3-input-review.md)
