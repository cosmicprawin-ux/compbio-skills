---
name: allosteric-mechanism-evidence
description: "Use when connecting predicted residue networks to mutational, binding, thermodynamic or functional evidence for an allosteric mechanism."
---

# Review experimental evidence for allosteric mechanisms

Define the proposed perturbation, remote functional response, protein construct/state and experimental readout before examining network hubs. Map experimental residue/variant numbering to the actual structural nodes and distinguish mutations, ligands, phosphorylation and other perturbations. Preserve assay conditions, measured effect direction, replicates and uncertainty.

Use a network to formulate a testable hypothesis. Correlation, centrality, a shortest path or contact rearrangement alone does not establish causal allostery. A mutation can alter folding, expression, stability, direct ligand contacts or local chemistry; review those alternatives and suitable matched controls before assigning a communication role.

Connect orthogonal evidence at its actual level: activity or binding change, NMR/dynamics, thermodynamic coupling or structural population shifts support different components of a mechanism. Report whether the experiment directly tested the predicted perturbation/path or is contextual literature evidence. A known functional residue used to select an analysis method is not an independent test label for that same tuned procedure.

Compare the predicted effect with simple alternatives such as distance to active site, conservation, baseline contact degree or a matched null selection where appropriate. Keep held-out perturbations separate when evaluating enrichment or prioritization; one protein's annotated residues do not establish transferable predictive accuracy.

Return an evidence table with perturbation/construct mapping, direct observation, alternative explanations, network result, and the cheapest discriminating experiment or archived analysis. The small metadata helper checks only whether named evidence fields are present; it does not validate the experiment, prove causality or select a clinical intervention. Withhold a mechanistic conclusion when functional/control evidence is missing.

## Evidence and implementation scope

Read [public source metadata](../../../../citations/by-skill/allosteric-mechanism-evidence.md) for the captured methods and limits. Use the separate execution and site profiles for tested commands and runtime; this scientific procedure does not select a cluster environment.

## Ensemble and energetic-coupling interpretation

- **SD-01** — Record state populations, transitions/timescales and the perturbation that could redistribute the ensemble; a single structure or static path cannot establish the population mechanism. Workshop review and examples motivate an ensemble interpretation; they do not establish equilibrium sampling or causal pathways in a new trajectory.
- **SD-02** — Retain all four states, a stated free-energy/sign convention, matched conditions and folding/solvation/reorganization controls before assigning energetic coupling to a local contact or communication route. Nonadditivity is property- and condition-specific; it does not by itself identify a unique atomic path.

[Source-located decisions](../../../../references/guide-187c9e24acefc411.md) · [public source metadata](../../../../citations/by-skill/allosteric-mechanism-evidence.md)

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/allosteric-mechanism-evidence.md)
