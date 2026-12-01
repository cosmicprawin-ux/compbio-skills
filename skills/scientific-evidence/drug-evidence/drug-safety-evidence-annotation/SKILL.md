---
name: drug-safety-evidence-annotation
description: "Annotate label-derived and spontaneous drug safety evidence without converting reports into incidence, causal claims or treatment advice."
---

# Drug Safety Evidence Annotation

Use for research annotation of SIDER and FAERS/openFDA evidence. First identify whether the requested endpoint is label-derived adverse-reaction presence, reported event count, reported frequency, disproportionality or a clinically adjudicated outcome. They are different observation processes.

SIDER aggregates public side-effect information and links the underlying label literature. Preserve drug identity, adverse-event terminology/version, label document and extraction context, including frequency qualifiers or placebo comparisons when present. Missing mention is not a verified negative; label-derived presence is not a prospective incidence measurement. The reviewed paper describes SIDER 4, while the archived official About page states development funding has ended. Bind any downloaded data to its own release and treat freshness as an explicit limitation rather than implying contemporary complete coverage.

FAERS/openFDA contains submitted reports and transforms/annotates records. Retain report/case identifiers, update/version sequence, suspect/concomitant role, indication, dates, reporter context and coding system. Resolve duplicate/follow-up reports according to the particular release's schema; a reporting event is not necessarily an independent person. Do not assume a documentation example's identifier shape proves current schema behavior.

Spontaneous reporting is affected by missingness, duplication, confounding by indication, publicity and exposure differences. Raw counts or disproportionality can support signal investigation but cannot establish causation, comparative safety or population incidence without appropriate denominators and study design. Neither a zero report count nor absence from a label certifies safety. Never produce patient-specific treatment recommendations from these resources.

Map compound forms carefully and retain terminology-level mappings (e.g. MedDRA concept versus free text). A source term merged into a broader phenotype must preserve its original identifier and relation. SIDER/FAERS and downstream Open Targets safety widgets may refer to overlapping underlying evidence; source count is not independent corroboration.

Return a source-role table, reporting limitations and deduplication plan, with separate columns for counts, denominators (often unavailable), event terminology and causal adjudication (not established by reports alone). Do not acquire patient-level bulk data for this documentation task.

Read [public source metadata](../../../../citations/by-skill/drug-safety-evidence-annotation.md) for saved-document identifiers, claims, locators and coverage gaps relevant to this workflow. Documents can be archived without being fully read; the citation map identifies the selected passages actually used. Resource rights and documented APIs are snapshots, not live service tests. Use only free public access permitted for the current task.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/drug-safety-evidence-annotation.md)
