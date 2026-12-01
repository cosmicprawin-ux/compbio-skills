---
name: disease-variant-assertion-curation
description: "Trace condition-specific variant and gene-disease assertions with conflicts, review status and evidence levels across ClinVar, ClinGen and CIViC."
---

# Disease Variant Assertion Curation

Use for scientific database annotation, evidence triage and benchmark-label provenance. Define the assertion unit before collecting labels: variant-condition, gene-disease, somatic molecular-profile/disease/therapy or population association.

ClinVar has distinct submitted and aggregated records. Preserve accession/version, submitter, condition identifiers, assertion type, classification, review status, evaluation date, method and conflicts. Keep germline classification, somatic oncogenicity and somatic clinical impact separate, and confirm the record type against release-matched primary documentation. The archived 2025 paper record was an abstract/metadata capture; use the matched official FTP field definitions for the export being interpreted. The January2026 README separates submitted SCV records from aggregate fields and explains review precedence; this does not implement the full aggregation algorithm. ClinSigSimple means at least one qualifying submitted classification and can disagree with the review-prioritized aggregate, so it is not a substitute for that aggregate. An allele included only in a classified haplotype/genotype has no direct individual-allele assertion. An aggregate classification must not hide conflicting assertions or expert-review context. Review status is an evidence-process descriptor, not an independent assay result.

ClinGen gene-disease validity concerns support for a specified gene-disease relationship, including inheritance and disease definition; it is not the pathogenicity of every variant in that gene. Preserve supportive and contradictory evidence categories and recuration date. In CIViC retain evidence-item versus assertion, molecular profile, disease, evidence type/direction, level, rating and curation status. A preclinical or inferential evidence item cannot be relabeled as clinical validation.

Use Orphanet for rare-disease nomenclature and curated gene relationships; distinguish phenotype hierarchy from exact disease equivalence. OMIM narrative references and DisGeNET associations can guide discovery, but preserve source evidence and current access/licence restrictions. Public papers or landing pages do not establish free unrestricted API/data access. Do not bypass registration or gates; record inaccessible documentation as a coverage gap.

GWAS Catalog associations concern variants/traits/studies and often tag linkage-disequilibrium regions. Association, mapped nearest gene, credible set membership and experimentally supported causal mechanism are distinct. Preserve ancestry, cohort overlap, genome build, effect allele, effect size type, uncertainty and trait ontology relation. Do not label every associated variant pathogenic.

For evaluation, avoid shared submitters, publications, families, cohorts, genes/homology or date leakage as appropriate. A relayed ClinVar/OMIM assertion in another database is not a new independent label. Output a condition-specific assertion ledger with disagreement and unresolved reference mappings; this workflow does not diagnose disease or make clinical recommendations.

Read [public source metadata](../../../../citations/by-skill/disease-variant-assertion-curation.md) for saved-document identifiers, claims, locators and coverage gaps relevant to this workflow. Documents can be archived without being fully read; the citation map identifies the selected passages actually used. Resource rights and documented APIs are snapshots, not live service tests. Use only free public access permitted for the current task.

## Release-sensitive applicability review (2026-11-29)

Newer ClinVar functional-data and2026 submission-schema records can describe assays supporting an assertion; retain the assay's molecular construct, endpoint, method and submitted result separately from germline pathogenicity, somatic clinical impact or oncogenicity. A functional observation is not itself a clinical classification, and several imports of one assay are not independent evidence. Preserve SCV/RCV/VCV accession versions and a raw response hash/retrieval time. This skill does not authorize submissions or alter source records.

Sources: [official source 1](https://ncbiinsights.ncbi.nlm.nih.gov/2026/03/02/update-clinvar-submission-api/)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/disease-variant-assertion-curation.md)
