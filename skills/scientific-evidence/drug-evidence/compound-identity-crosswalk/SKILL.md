---
name: compound-identity-crosswalk
description: "Choose and audit chemical identifier crosswalks across PubChem, ChEBI, UniChem and ChemSpider while preserving molecular identity."
---

# Compound Identity Crosswalk

Use this for chemical entity resolution and cross-database annotation. A name match is a candidate mapping. A connectivity match is a relationship, not proof of identical stereochemistry, isotope, charge, protonation, tautomer or salt composition.

Choose the resource for the question:
- PubChem distinguishes depositor substance records, standardized compound records and assays. Computed descriptors such as XLogP are not new measured endpoints.
- ChEBI provides entities and ontology classes. A class, role or conjugate relationship cannot be substituted for one exact molecule.
- UniChem provides structure-based links. Record whether the query used exact structure or connectivity search; connectivity intentionally admits differences requiring review.
- ChemSpider is an aggregation/index route; retain source attribution and current access restrictions. A saved landing page does not verify its API.

Before joining, retain input identifiers, original structure representation, full standard InChI/InChIKey where available, stereochemistry, charge, isotopes, components and normalization policy. Preserve parent-child relationships as edges; do not silently replace salts or stereoisomers with parents. Keep one-to-many and unmapped results explicit. A partial InChIKey connectivity block cannot establish exact identity.

For assay links, carry the measured material, batch/form where available, assay organism and target construct/isoform, endpoint/relation/units and original citation into the joined record. Multiple aggregators citing the same assay are one evidence lineage. Cross-link quantitative binding interpretation to the binding/assay track; do not interpret identifier counts as affinity measurements.

Return a mapping table with relation (exact/candidate/parent/connectivity/ontology-class/unresolved), evidence locator, normalization decisions and excluded cases. Stop exact mapping when stereo or reference structure is missing. Check current API documentation before queries; legacy ChEBI SOAP examples predate the verified ChEBI 2.0 REST transition. Do not download whole structure collections for a small crosswalk.

Read [public source metadata](../../../../citations/by-skill/compound-identity-crosswalk.md) for saved-document identifiers, claims, locators and coverage gaps relevant to this workflow. Documents can be archived without being fully read; the citation map identifies the selected passages actually used. Resource rights and documented APIs are snapshots, not live service tests. Use only free public access permitted for the current task.

## Applying the evidence to the requested task

When exact identity cannot be established, return the candidate/connectivity/parent relation and unresolved stereochemical or reference fields. The lack of an exact mapping need not erase a supported broader relationship.

## Release-sensitive applicability review (2026-11-29)

When reading PubChem properties, distinguish the current SMILES field, which includes supported stereochemical/isotopic information, from ConnectivitySMILES, which omits that information. The earlier IsomericSMILES and CanonicalSMILES labels occur in historical exports; retain the original fields and record any semantic mapping rather than treating the names as proof of exact molecular equivalence. Prefer the documented names in new requests and inspect the actual returned keys. This does not assert that every legacy API alias has stopped working. The RDF version-history example contains an inconsistent displayed link label; use the actual schema/predicate and glossary, not a copied arrow alone.

Sources: [official source 1](https://pubchem.ncbi.nlm.nih.gov/pcfe/docs/markdown/glossary.md) · [official source 2](https://pubchem.ncbi.nlm.nih.gov/pcfe/docs/markdown/pug-rest.md) · [official source 3](https://pubchem.ncbi.nlm.nih.gov/pcfe/docs/markdown/rdf-version.md)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/compound-identity-crosswalk.md)
