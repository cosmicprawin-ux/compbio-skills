---
name: bioactivity-record-curation
description: "Trace ligand assay measurements to their source and normalize compatible molar units while preserving endpoint, censoring and assay context."
---

# Curate bioactivity records

Match the requested scope: retrieval, compatible-unit conversion, or cross-record comparison. A limited conversion can succeed while target context or independence remains unresolved; state the limit rather than inventing missing fields.

Preserve published and standardized fields side by side: source release/retrieval date, resource-qualified activity/document/assay/target/molecule IDs, endpoint, value, unit, relation, and validity/duplicate comments. Carry target entity type, species, construct and assay conditions when available. Do not infer a missing published unit from the standardized unit or silently replace the published value.

For concentration normalization, confirm a concentration-valued endpoint, a compatible unit and finite values (positive for a logarithm). Record the conversion factor to molar concentration; derive p = -log10(C/M) only when appropriate. Reverse inequalities under this decreasing transform, including interval endpoints and strict versus inclusive bounds. Keep censored values as bounds, not exact observations.

Recognize already logged values to avoid a second log. A mass concentration needs an explicitly justified molecular form and molecular-weight conversion; otherwise retain the original unit. Missing pChEMBL does not make a record unusable; a derived log bound is not a database-provided exact pChEMBL value.

Compare or aggregate only after defining compatible endpoints, entities, methods and conditions. IC50, Ki and Kd retain their identities even on one logarithmic scale. A protein complex is a legitimate target; a shared name does not establish the same construct. Retain distinct experiments within a paper when identifiable.

Resolve repeat citations through original measurement lineage before counting replicates or splitting data. Matching numbers, overlapping authors or repeated database rows alone do not settle experimental independence.

Review flags, unusual values and powers-of-1000 discrepancies against the source. A validity flag triggers review, not automatic deletion; historical curator ranges and study-specific highest-pKi filters are not universal gates. Record exclusion/aggregation rules and sensitivity when material.

Return a row-level audit of original and derived quantities, units/relations, transformations, disposition/reason, provenance and unresolved fields. When deduplication or sampling is requested, report returned rows, eligible rows, confirmed measurement-lineage groups and unknown-lineage records separately.

## Release-sensitive applicability review (2026-11-29)

For ChEMBL37-era records, inspect ACTIVITIES.MODALITY before pooling data: targeted-protein-degradation observations are not automatically binary-binding affinities. Preserve endpoint, construct, assay context and source IDs even when a modality flag is present; a missing flag is not proof of no degradation mechanism.

Reconcile tautomer/compound merges against the frozen prior release and keep the crosswalk, because record counts and apparent duplicates can change after curation. Check queries using deprecated CURATION_LOOKUP, PROTEIN_CLASS_SYNONYMS, CELL_DICTIONARY.CL_LINCS_ID or ASSAYS.CURATED_BY against the actual schema.

The announcement's prose and displayed field count are inconsistent, so this is an identified-item list, not an exhaustive schema migration. Historical releases remain valid frozen cohorts when declared.

Sources: [official source 1](https://chembl.blogspot.com/2026/05/chembl-37-is-here-bigger-cleaner-and.html) · [official source 2](https://www.ebi.ac.uk/chembl/api/data/status.json)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bioactivity-record-curation.md)
