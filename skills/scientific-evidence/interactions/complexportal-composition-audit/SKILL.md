---
name: complexportal-composition-audit
description: "Interpret Complex Portal composition, stoichiometry, nested subcomplexes, molecule sets, versioning, and curated versus predicted evidence without inventing direct contacts."
---

Use for a small supplied Complex Portal record, comparison of composition variants, or preparation of a complex manifest. Start with CPX identifier, version/release, evidence origin, taxon/context, and cited evidence. This workflow does not infer assemblies from a PPI network.

1. Distinguish manually curated records, physical interaction evidence, homology/orthology/paralogy inference, curator inference and ML-predicted assemblies. Record the actual ECO codes and source lineage rather than treating every CPX accession or high-confidence label as experimental verification. The bounded 2025 fulltext reading below replaces the older abstract-only coverage for this decision.
2. Preserve all participants and their types: proteins including isoforms/processed chains, small molecules, nucleic acids, subcomplexes, or alternative molecule sets. Record each identity, component taxon, reported stoichiometry, its semantics, and supporting source. Species-specific entry labels do not justify erasing component taxa in mixed-species host–pathogen complexes ([public source metadata](../../../../citations/by-skill/complexportal-composition-audit.md)).
3. Preserve hierarchy before flattening. Nested subcomplex copy counts multiply only when each count is explicitly known and denotes multiplicity. Unknown stoichiometry remains unknown, not one. Detect cycles and unresolved references. Maintain links to the original nested nodes and count provenance. A fractional ratio or range is retained as reported and reviewed, not silently converted to molecular copies.
4. Alternative paralog molecule sets are alternatives, not a bag of simultaneous participants. Keep the choice set unresolved unless evidence selects members. Composition variants and distinct isoform/processed-chain accessions remain separate ([public source metadata](../../../../citations/by-skill/complexportal-composition-audit.md); [public source metadata](../../../../citations/by-skill/complexportal-composition-audit.md), composition paragraph).
5. Read export scope. The ComplexTab UniProt-only column is a protein summary, including nested proteins and identifier extensions with stoichiometry in parentheses; it does not recover omitted RNAs, metabolites or full topology. Preserve the full participant representation for a complete assembly. Do not add every pair as direct binding merely because they share a complex ([public source metadata](../../../../citations/by-skill/complexportal-composition-audit.md)).
6. Compare composition only under declared identity rules including version, evidence class, component identities/taxa and stoichiometry. Do not use a shared name or protein set alone to merge variant complexes. Track revisions: the 2022 paper describes evidence-driven updates to components, stoichiometry and function ([public source metadata](../../../../citations/by-skill/complexportal-composition-audit.md)).

Return a hierarchy-preserving manifest, optional clearly labeled protein-only projection with unresolved factors, a version/change ledger, and a list of evidence gaps. Show the difference between complex membership, topology and direct physical contact. Unknown is explicit, and inferred/predicted origin remains visible after flattening.

Data rights: the 2022 paper states Complex Portal data are CC0 ([public source metadata](../../../../citations/by-skill/complexportal-composition-audit.md)); this is a dated source statement, not fresh license verification for every future release. Article/document/software licenses remain separate. See [public source metadata](../../../../citations/by-skill/complexportal-composition-audit.md) for rights and failed/shell receipts.

Use explicit participant/component/stoichiometry records for any flattening or composition audit. Preserve reported ratios/ranges, mapping ambiguity and provenance instead of inventing integer subunits. A locally defined output schema is not a certified native Complex Portal parser, live-coverage assessment or independent-sample count.

## Implementation scope

A selected flattening implementation must retain the nested participant identities, unknown multiplicities and reported ratios/ranges described above. Verify its supported schema before use. The illustrative positive-integer contract does not cover every reported stoichiometry.

## Version-specific evidence, lifecycle and export decisions

The archived Complex Portal 2025 paper (DOI 10.1093/nar/gkae1085; PMC11701666) maps ECO evidence classes to illustrative 1–5 star categories in Table 3. Physical-interaction and mixed-species experimental evidence are category 5; homology/orthology/paralogy inference is category 4; curator inference is 3; ML prediction with additional/combinatorial evidence is 2; ML-only prediction is 1. Preserve code and category together, with the actual cited evidence. These are evidence categories, not an experimentally calibrated probability of existence, a direct-contact guarantee or a rank on one common numerical predictor score. The paper distinguishes ECO-based portal filters from future filtering by predictor-assigned confidence values.

A retained accession can refer to a predicted complex removed from a later external source. The paper describes preserving such accessions while removing them from browse results and marking them “not supported by current external data sources anymore”. Retain lifecycle/status and source version; do not treat a resolvable ID as evidence of current support, or its removal as proof the assembly cannot exist.

For the paper-version download contract, per-species FTP files separate manually curated from ML-predicted complexes. Preserve this class/source provenance when selecting or merging files, including overlapping training/reference lineage. Keep the full nested participant representation; the updated viewer exposes subcomplex participants and the navigator retains stoichiometry only when known. A protein-only projection remains lossy. Verify a future release/schema before implementing a client.

The paper reports data CC0 and code Apache 2.0, while this article itself is CC BY 4.0. Keep those distinct dated rights statements and original attribution; they do not license every linked third-party artifact. Historical 2025 counts are not current coverage or independent biological sample counts. No live parser/API, prediction model or biological result was tested here.

Consult cited original methods for the actual evidence/lifecycle/export scope. Public metadata does not include tagwise source packets, review files or whole-paper validation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/complexportal-composition-audit.md)
