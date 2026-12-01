---
name: bioactivity-affinity-evidence
description: "Interpret quantitative small-molecule bioactivity and choose affinity evidence sources for assay-aware comparisons."
---

# Bioactivity affinity evidence

Define the requested physical endpoint and target construct before selecting records. Use BindingDB for measured small-molecule affinity context, ChEMBL for assay/target annotation, and PubChem BioAssay for depositor protocols and result definitions. For a structure-linked task, inspect the actual PDBbind or Binding MOAD release and its access terms; historical open releases do not establish current free access.

ChEMBL Binding(B) is an assay category, not proof every row is equilibrium Kd. IC50, Ki, Kd and EC50 are not interchangeable. Convert positive exact concentration values to molar before pActivity = -log10(value_M); preserve inequalities and reverse their direction under the decreasing logarithm. An IC50-to-Ki conversion needs its valid mechanism/model and substrate conditions, not a guessed multiplier.

Deduplicate at underlying publication/patent + assay + chemical entity + target construct + endpoint + conditions. Shared imports among BindingDB, ChEMBL and PubChem are not independent confirmation. Keep contradictory measurements as source-resolved observations before any aggregation. A co-crystal structure does not prove that an affinity measured on another construct belongs to that exact complex. Report frozen release, eligible rows and unresolved mappings; never substitute database headline size for usable independent observations.

Read [public source metadata](../../../../citations/by-skill/bioactivity-affinity-evidence.md) when selecting a source or checking a database-specific assertion. Its source IDs resolve in the track materials manifest and claim index. Use the shared offline audit example for endpoint, condition, pairing and evidence-type rejection checks; these checks do not establish live database availability.

## Applying the evidence to the requested task

BindingDB records are document-centered, with potentially several assays/measurements per entry. Count documents, assays, observations and independent groups separately. Trace shared imports to their original measurement without collapsing independent experiments merely because they share a publication.

Unit-factor or target-subtype discrepancies trigger source review, not silent rescaling or reassignment. Distinguish original experimental/analysis errors from curation errors, retaining raw and justified corrected values. A co-crystal/PDB annotation is not proof of a matched affinity construct or current redistribution rights.

Return the requested eligible rows, conflicts and unresolved identity/condition fields. A bounded source/endpoint audit does not require model fitting or a full database download.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bioactivity-affinity-evidence.md)
