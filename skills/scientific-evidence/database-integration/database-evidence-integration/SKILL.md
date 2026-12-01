---
name: database-evidence-integration
description: "Reconcile measurement provenance across scientific databases without conflating endpoints, source reuse or predictions."
---

# Integrate scientific database evidence

Set the requested comparison and endpoint before joining records. This skill reconciles small evidence sets; use endpoint-specific methods for interpretation and separate execution guidance for retrieval. A lookup, provenance audit or unresolved comparison can finish without inventing an aggregation or training task.

Preserve submitted and resource-qualified mapped identifiers, versions, mapping evidence and ambiguity. Check entity dimensions material to the task: species, isoform/construct, mutation coordinate reference, complex partners, ligand connectivity/stereochemistry and salt/protonation form. A resolvable identifier routes to a record; it does not establish biological equivalence. Do not demand every dimension for every task; retain unknowns and identify those preventing the requested comparison.

Keep evidence roles explicit: measurement, computed energy, model prediction, curated assertion, association or index pointer. A pointer and its experiment are not separate observations; a prediction attached to an experimental structure remains a prediction. Record endpoint, relation/range, published value/unit, standardized value/unit, method, conditions, uncertainty and sign convention where relevant. Shared pChEMBL does not merge Kd with IC50; folding stability, fitness and binding change remain different labels.

Keep original document and experiment/table/measurement identity alongside resource record ID, release/retrieval date, correction/version lineage and transformations. Group repeated representations only with evidence for shared measurement identity and compatible entity/endpoint/context. Different experiments in one paper can be distinct; matching values alone are insufficient. Unknown lineage stays unknown. The same measurement identity with inconsistent values is a conflict to resolve against version/correction and source evidence, not to silently average. Preserve conflicting values and the resolution rationale.

Return a comparison table with per-record disposition (comparable, separate context, unresolved mapping/lineage, or conflicting), reasons and lineage links. If aggregation is requested, document eligibility/weighting and contributing original measurements. Report resources, returned rows, eligible rows, confirmed lineage groups and unknown-lineage records separately; traceability does not prove lab/study independence. For requested model training, document relevant entity/study/assay split constraints and post-filter counts. Record counts alone do not establish independent samples.

A lightweight table with linked provenance is sufficient; formal PROV serialization is optional. The archived offline helper reviews explicitly supplied identities; it is not an entity resolver or scientific deduplicator. Source documents, database contents and code retain separate rights.

Read [source decisions and limits](../../../../references/guide-2144a1841c68df5f.md) and [public source metadata](../../../../citations/by-skill/database-evidence-integration.md) for bounded read scope. Use the qualification and source limits recorded in those notes when interpreting the table.

Execution and site details remain separate: [Execution context](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/provenance/database-bounded-public-lookup/SKILL.md) · [Execution context](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/provenance/database-provenance-packaging/SKILL.md) · [Palmetto profile](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/sites/palmetto/palmetto/provenance/palmetto-database-documentation/SKILL.md). This grants no installation or execution authorization.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/database-evidence-integration.md)
