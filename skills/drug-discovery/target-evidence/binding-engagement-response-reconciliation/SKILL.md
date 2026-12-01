---
name: binding-engagement-response-reconciliation
description: "Use when integrating biochemical affinity, cellular target engagement, kinetics and phenotypic response without conflating endpoints or claiming unsupported causality."
---

# Reconcile binding, engagement and cellular response

Build an identity/context ledger before reconciling evidence: exact compound/form, target sequence/construct or isoform, biological matrix/cell line, target abundance, treatment time, dose and measurement conditions. Keep evidence from unmatched constructs, compounds or cell contexts separate and explain any bridging assumption.

Label what was actually measured. Kd is an equilibrium binding endpoint under specified conditions; Ki depends on an inhibition model; engagement competition IC50 depends on the tracer/assay conditions; thermal shifts describe stress-dependent soluble-protein behavior; viability or functional IC50 describes a cellular response. Convert compatible units with provenance, but never average these endpoints as one affinity.

For BRET-based engagement, record fusion target, expression, tracer identity/concentration, nonspecific/background signal and compound interference controls. Equilibrium titration and washout/residence-time experiments require different assumptions. A ligand binding a distinct site without displacing the tracer can be a competition-assay false negative; an absent competition signal alone does not exclude engagement. Intracellular activation, transport, metabolism, endogenous competitors and target complexes can change the relationship to biochemical measurements.

Organize orthogonal evidence by what it can rule in or out. Concordant cellular engagement, target-proximal functional readouts and appropriately controlled genetic/site perturbation can strengthen a mechanism argument. Rescue or knockout may be confounded by altered cell state or target expression. Phenotypic potency alone does not identify the physical target; direct binding evidence alone does not establish the cause of a phenotype.

Investigate disagreements as hypotheses with the cheapest discriminating control: verify identity and units, compare exposure/context, measure abundance/background or test a matched orthogonal assay. Keep absence of evidence separate from a well-powered negative result; a negative thermal shift does not exclude engagement.

Return a table of endpoints, contexts, direct observations, assumptions and unresolved alternatives. Describe the supported claim at each level—binding, cellular engagement, target-proximal mechanism and phenotype—without collapsing them into one confidence score. The local helper inventories identity-matched endpoint classes only; it cannot certify assay quality, direct binding or causality.

## Sources and qualification

Read [public source metadata](../../../../citations/by-skill/binding-engagement-response-reconciliation.md) for version-specific references and limitations. Use the separate execution profile for tested commands and native scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/binding-engagement-response-reconciliation.md)
