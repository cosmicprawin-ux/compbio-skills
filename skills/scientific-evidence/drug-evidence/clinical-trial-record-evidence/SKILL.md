---
name: clinical-trial-record-evidence
description: "Review ClinicalTrials.gov protocol and summary-results metadata while preserving study history, status, outcomes and provenance."
---

# Review clinical-trial record evidence

Use this for research documentation and candidate-development context. Identify NCT record, version/snapshot date, sponsor, intervention identity and role, condition, study design/population, phase when applicable, recruitment/completion status, update/verification dates and linked publication/registry references.

Read protocol and results as separate parts. NLM's saved help describes protocol fields and says some records also contain results: participant flow, outcomes and adverse events. Completion or recruitment status does not establish a result's direction, statistical support, safety, efficacy or regulatory approval. Check posted results separately and distinguish missing results from evidence of no effect.

For reported outcomes retain the prespecified endpoint, time frame, group/comparator, analysis population, effect measure, uncertainty, missingness and changes across record versions. Retain participant, arm, outcome and subgroup denominators; registry summaries do not supply independent patient-level observations. Preserve reported versus analyst-derived statements and disagreements with linked papers.

The2024 NLM technical bulletin documents API2.0, OpenAPI, JSON, ISO8601 dates, enumerated fields and CommonMark. The NLM announcement retires the classic API on25June2024. These dated notices are migration context, not validation of the exact2026 field paths/enums. Inspect current official schema before implementing a live client; do not copy historical XML paths into a modern parser.

The example helper uses internal normalized field names (such as has_results), not a promised native API schema. Missing metadata remains missing; string values like 'false' are not boolean false. It records unknown approval and efficacy rather than generating clinical labels. No actual trial query, current live API, registration submission, patient recommendation or regulatory/legal determination was performed.

Read [public source metadata](../../../../citations/by-skill/clinical-trial-record-evidence.md) cell-10 through cell-13. Follow generic bounded retrieval and provenance guides separately; this scientific skill contains no scheduler/site commands.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/clinical-trial-record-evidence.md)
