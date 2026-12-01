---
name: drug-target-evidence-curation
description: "Select and trace drug-target and target-disease evidence across curated pharmacology and integrated drug discovery resources."
---

# Drug Target Evidence Curation

Use for scientific annotation of drug-target mechanisms, pharmacology and target-disease evidence. Define which relation is required: measured binding, functional modulation, annotated mechanism of action, development indication, gene-disease association or an aggregate score. Keep these relations in separate fields.

Start with expert-curated pharmacology (GtoPdb) for ligand/target/action and linked experimental references. Use DrugCentral for integrated drug mechanisms and annotations, and DGIdb for discovery of normalized drug-gene interactions and their source lineages. An interaction category or druggable-gene label alone is not direct binding evidence. DrugBank public papers describe resource scope; they do not authorize gated data/API access, redistribution or acceptance of a licence.

For Open Targets, inspect the data source and evidence item before using a target-disease association score. Evidence is standardized into reference target/disease entities; an association aggregates multiple evidence scores. Its normalized score is not an affinity, probability of clinical success, causal effect size or independent replication count. Preserve direct versus ontology-propagated associations and the source weighting/aggregation version.

For each relation retain drug exact identity, target gene/protein identifiers, species, isoform/construct/complex, action direction, endpoint and units where measured, source evidence ID, PMID/DOI, evidence date and disease ontology identifier. Distinguish a drug's maximum stage over all indications from the stage for the particular disease pair. A clinical-stage join through mechanism-of-action does not itself establish efficacy for a different indication.

Deduplicate by the underlying publication/assay/cohort and annotation chain across databases. GtoPdb/DrugCentral/DGIdb/Open Targets can reuse upstream evidence including ChEMBL; four links do not constitute four experiments. For quantitative binding or IC50 comparison, use the binding/assay skill rather than collapsing functional and affinity endpoints.

Return an evidence ledger with the exact relation, action direction and support type, plus contradictions and missing mechanism/species details. Use current saved rights statements only for their stated scope: Open Targets Platform's CC0 designation and its source-licence table do not imply every upstream source obtained directly has the same permissions.

Read [public source metadata](../../../../citations/by-skill/drug-target-evidence-curation.md) for saved-document identifiers, claims, locators and coverage gaps relevant to this workflow. Documents can be archived without being fully read; the citation map identifies the selected passages actually used. Resource rights and documented APIs are snapshots, not live service tests. Use only free public access permitted for the current task.

## Applying the evidence to the requested task

For a narrow annotation request, return the requested relation with its source support and limits. Do not require an efficacy dossier before reporting a curated mechanism annotation; do not upgrade that annotation into independently measured binding or therapeutic evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/drug-target-evidence-curation.md)
