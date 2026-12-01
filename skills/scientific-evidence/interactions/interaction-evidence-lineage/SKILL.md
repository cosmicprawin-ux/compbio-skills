---
name: interaction-evidence-lineage
description: "Audit IntAct and BioGRID interaction records for evidence type, assay context, expansion, and publication-experiment lineage before network use."
---

# Interaction evidence lineage

Use when interpreting individual molecular interaction records or reconciling small extracts from IntAct and BioGRID. This is an evidence audit, not a prediction or a database download workflow.

1. Read experimental system, interaction type, interaction sign, and original paper figure/table context. Retain provenance even when a harmonized view is created.
2. Keep physical association, genetic interaction, co-complex association, direct binding, computational inference and explicit negative observations distinct. BioGRID's physical/genetic class is broader than direct binding ([public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md); [public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md)). A genetic edge is not evidence of a molecular contact. A physical affinity-capture edge can be mediated by other molecules.
3. Preserve assay, participant taxa, experimental host/cell line, bait/prey roles, isoforms, tags, mutations, fragments, throughput and conditions. Bait is an experimental capture role, not an inferred causal arrow. Host organism is not necessarily either participant's source organism ([public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md)).
4. Preserve n-ary source identity and any matrix/spoke expansion annotation. Every projected binary edge points back to the same original evidence object. A spoke edge is not an independently measured pair; an unmeasured prey/prey edge is not established. Do not infer expansion if absent—mark unknown ([public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md)).
5. Keep database rows, assay experiments, papers, and independent biological evidence counts separate. Canonicalize citation aliases through verified PMID/DOI crosswalks; preserve every source row. Group duplicate cross-database curation only when publication AND experiment lineage match, with compatible assay/participants/context. If experiment lineage is unavailable, leave potential duplicates unresolved. **Never merge every record with one DOI:** one paper can contain multiple protocols and interactions ([public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md); [public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md)). Reciprocal bait/prey experiments remain distinct.
6. Preserve score name, numeric value, sign/censor relation, unit, calibration method and dataset. A p-value, SGA score, MIscore, or database count is not interchangeable with probability of true direct binding. Unknown is not zero. Reject boolean/nonfinite numeric values in the illustrative validator; do not average heterogeneous scores ([public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md)).
7. Report conflicts and explicit negatives with their tested constructs/conditions. Missing records are untested/unknown. Require source-level support before calling an association direct; IntAct's direct category excludes an unseen bridging molecule ([public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md)).

Return an evidence table (source IDs, citation, experiment lineage, assay/type, participant identities/taxa, host/context, construct features, roles, sign, expansion, score semantics), a duplicate-lineage ledger, and unresolved questions. State retrieval scope and count units. No accuracy or independent-sample-size estimate follows from this audit alone.

Format/API limits: IntAct Interaction Search is binary; export representations differ. MI-JSON omits some free text, aliases and interactor cross-references. Record format and query; do not infer absent fields were absent from the experiment ([public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md); [public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md); [public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md)). Data rights: IntAct CC BY 4.0; source-document and software rights are separate. BioGRID data license is unresolved in this bundle.

See [public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md) and [public source metadata](../../../../citations/by-skill/interaction-evidence-lineage.md). Validators are local conservative adaptations, not the databases' official ingestion rules. They do not contact APIs.

## Applying the evidence to the requested task

Apply the explicit source/measurement-lineage checks in this skill to supplied records. Selecting or implementing a parser is a separate task with its own format and authorization requirements.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/interaction-evidence-lineage.md)
