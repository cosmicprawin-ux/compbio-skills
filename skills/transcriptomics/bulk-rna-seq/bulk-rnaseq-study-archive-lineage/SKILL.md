---
name: bulk-rnaseq-study-archive-lineage
description: "Resolve bulk RNA-seq study, sample, library, experiment and run provenance across public archives without duplicating records or inflating biological sample counts."
---

Use this skill for the provenance decision after locating a study, rather than generic database search. Build an evidence-backed accession graph. Keep study/project, BioSample/source material, expression sample, library, experiment, run, read files and processed matrix columns as distinct objects.

GEO is useful for study/sample annotations and processed files; original reads may be linked through SRA. ENA distinguishes study, sample, library/instrument experiment, read-file run and derived analysis. BioProject groups related work and links archival records; BioSample describes source material. None of these accessions alone proves an independent donor. Preserve an explicit biological-unit mapping if the study supplies one, otherwise keep that identity unresolved.

ArrayExpress is a BioStudies collection: use its current record and retain legacy accessions and redirects. Its raw sequence reads may be brokered to ENA. BioStudies may host files or point to another archive, so a landing-page link is not a second independent experiment.

For every resolved edge, store source URL/accession, retrieval date, original metadata checksum, the actual relation field or passage, and uncertainty. An overlapping archive representation is deduplicated only through verified accession/crosswalk evidence; do not merge on title similarity. Preserve study-vs-umbrella-project relations and explicit conflicting links rather than flattening them.

Before using processed data, identify assigned/estimated counts versus normalized values, feature/reference versions and any transformations. Attach each matrix column to the documented sample/library object. Preserve exclusion and technical-collapse policies. Public metadata may lack donor, protocol or reference details; unknown fields stay unknown and may block a particular downstream model.

Respect source-specific licensing, study permissions and access restrictions. Publicly readable metadata does not grant a blanket license for every linked file. Collect bounded metadata and relevant manuals/papers; route controlled data through its proper access process rather than attempting a public-data workaround.

Qualification examples stay separate: GSE60450 has a documented project/SRA relation and a twelve-library count table; the ENA SRP033351 response is only five returned run records with blank library-name fields. It is not joined to GSE60450, does not describe its donor structure and does not establish the size of its own full study.

Read [public source metadata](../../../../citations/by-skill/bulk-rnaseq-study-archive-lineage.md) for the accession-grain checks, archived documents and unresolved live-access limits.

## Practical result and retained limits

The verified GSE60450 relationship is PRJNA258286/SRP045534; retain the twelve-library table and sample-grain evidence. The separate SRP033351 receipt contains only five returned runs with five blank library names, not a complete study count or donor map. Return an accession graph with source relation field/passage, retrieval/checksum, study-versus-umbrella role, library/run/read/processed-column mapping and unresolved edges. A missing donor or metadata edge can be reported without inventing a study merge or claiming downstream model readiness.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-study-archive-lineage.md)
