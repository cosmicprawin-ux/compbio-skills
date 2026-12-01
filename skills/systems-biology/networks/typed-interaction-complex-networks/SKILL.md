---
name: typed-interaction-complex-networks
description: "Build interaction and protein-complex graphs that retain direction, relation types, evidence lineage, contradictory signs and complex stoichiometry."
---

# Evidence-aware interaction and complex networks

Use when integrating physical interactions, directed signaling, TF regulation, ligand-receptor priors or complex memberships. NetworkX is a graph representation and algorithm toolkit. It does not supply experimental evidence or resolve biological causality.

## Required inputs

Each node needs a nonblank stable identifier, identifier namespace, organism and entity kind. Each edge needs source/target identifiers, relation type, direction semantics, sign when meaningful, evidence source and original experimental/citation lineage, version, condition and whether the edge is observed, curated, predicted or inferred. Keep isoform and PTM resolution explicit. A complex requires its own identity, member list, membership provenance and stoichiometry when known. Unknown stoichiometry remains unknown rather than becoming one.

## Workflow

1. Define the question and allowed relation types before loading a graph: physical binding, membership, regulation, coexpression, functional association and ligand-receptor prior are different evidence. Do not interpret an undirected association as directed binding or split a complex into experimentally observed pairwise contacts.
2. Harmonize identifiers with an auditable mapping table. Retain ambiguous mappings and unmapped nodes; do not choose arbitrary aliases. Reject empty/whitespace IDs, empty metadata dictionaries as proof of identity, booleans as counts/stoichiometries and nonfinite weights. Stoichiometric counts must be positive and compatible with the declared representation; unknown values are nullable.
3. Use a directed multigraph when multiple relations or evidence items connect the same entities. Preserve an edge key and original evidence per record. Opposing regulation signs remain separate edges; summarize disagreement rather than silently overwriting one sign. Keep directed and undirected semantics explicit in exports.
4. Represent complexes as entity nodes with typed membership edges or a documented hypergraph equivalent. Preserve subunit multiplicity, alternatives, species and context. Pairwise projections are derived convenience views: label them as projections and retain a route back to the original complex. A heteromeric receptor cannot be replaced by its most abundant subunit.
5. Two databases citing the same paper are source overlap, not two independent validations. Report counts of original lineages alongside database-record counts. Do not turn a confidence score into a calibrated probability without validation.
6. Apply graph algorithms to the selected semantic view. A shortest path in a mixed graph is a graph-theoretic route, not established biochemical signal flow. Document direction/sign constraints, allowed edges, node mapping, evidence exclusions, disconnected entities and sensitivity to alternative graph views.
7. Export both the evidence-preserving graph and any summarized view. Include source/license versions and unresolved conflicts. Test round trips for parallel edges, signs, relation labels and complex membership/stoichiometry.

## Outputs and checks

Produce a typed graph, identity map, evidence-lineage ledger, complex membership table and derived-view specification. These checks verify representation behavior; they do not verify the truth of any biological interaction.

## Boundaries

OmniPath and regulon collections integrate heterogeneous priors with resource-specific licenses and scope. Expression, topology, centrality and literature frequency cannot substitute for interaction measurement in the requested condition. Missing direction, sign or context must stay unknown. A graph-supported hypothesis still needs an appropriate independent experiment.

## Saved references

- [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md).
- [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md).
- [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md).
- [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md).

Source-derived claims and exact passage locators are in [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md). Implementation interpretation is separated in [public source metadata](../../../../citations/by-skill/typed-interaction-complex-networks.md). The [execution profile](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/cellular-system-controls/SKILL.md) documents the limited checks.

Return both the evidence-preserving graph and any explicitly derived view, retaining contradictory signs and unknown stoichiometry. Native NetworkX checks establish graph representation and roundtrip mechanics; duplicate database citations do not add independent experiments and centrality/path algorithms do not establish causal biology.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/typed-interaction-complex-networks.md)
