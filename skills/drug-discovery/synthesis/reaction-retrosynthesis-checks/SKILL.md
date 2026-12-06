---
name: reaction-retrosynthesis-checks
description: "Audit reaction-center maps, explicit co-reactants, elemental balance and one-step retrosynthetic/forward graph consistency without treating template matches as experimental route feasibility."
---

# Audit reactions and retrosynthetic disconnections

1. Define the task: a formal disconnection, a forward template check, or a full route search. Pin reactant/product chemical states and reaction templates. Preserve original atom maps and any invented/unmapped atom assumptions.
2. Audit uniqueness and correspondence of mapped reaction-center atoms. Center-map agreement is not complete mapping of every atom in a molecule; retain native product-origin information where available.
3. Include required co-reactants/byproducts when checking element, isotope, charge and exact-mass accounting. The tested amide disconnection includes water explicitly. A template that silently adds/removes atoms must be explained or rejected.
4. Sanitize and deduplicate candidate products, then verify the intended target's chemical identity and stereochemistry. Multiple graph-restoring paths do not imply that every path is experimentally viable.
5. For actual planning, keep precursor stock, policy/model revision, search limits, reaction conditions, chemoselectivity and route evidence separate. Availability in a stock is not a yield or scale-up guarantee.
6. Report which checks passed and what remains untested. A formal backward/forward round trip validates the graph transformation, not reagents, conditions, yields or multistep synthesis.

For a declared restricted amide transformation, use explicit mapped graphs, allowed bond changes and water accounting. Check map uniqueness, atom/isotope/charge/mass balance, reconstruction and unchanged stereocenters. Reject out-of-class inputs; formal primary-amine/secondary-amide bookkeeping is not arbitrary reaction chemistry or synthesis feasibility.

[Runtime, templates and planning boundary](../../../../references/guide-c30f1afea5ff4ac2.md) distinguishes native execution from collected AiZynthFinder documentation.

## Applying the evidence to the requested task

Report heuristic accessibility, route-search success and laboratory synthesis evidence separately. Preserve stock, timeout/search budget and property-versus-synthesis trade-offs when a planner is actually used. Return route-found, no-route-within-budget or untested; an ASKCOS route is neither necessary nor sufficient for experimental synthesizability.

Formal mapped round trips remain valid graph checks without stock/yield evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/reaction-retrosynthesis-checks.md)
