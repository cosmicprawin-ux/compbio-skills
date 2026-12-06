---
name: solution-ensemble-evidence
description: "Interpret SASBDB, PED and PDB-IHM ensemble and restraint evidence, preserving experimental inputs, computational generation and held-out validation."
---

# Solution Ensemble Evidence

Use this skill for disordered proteins, small-angle scattering, ensembles or integrative structural models. Read [resource-selection.md](../../../../references/guide-3dd8bbee5cc3f3d3.md) and the relevant source records before selecting evidence.

SASBDB links scattering data with sample/condition metadata, derived models and fits. A fitted model is a solution compatible with specified data and assumptions; an excellent fit alone does not establish uniqueness. Preserve sample concentration, buffer, pH, temperature when available, composition/oligomeric state, background subtraction, q-range and any model assumptions.

PED is a mixed resource. PED 2027 was released in September 2026 and its paper was published 27 October 2026. It includes experimentally determined/refined ensembles and explicitly computational collections. Do not label every PED entry experimental. Inspect collection, sequence/construct, method, raw observables, sampling, refinement/reweighting, forward models, conformer weights and independent validation.

Distinguish entry, ensemble, conformer and independent protein/experiment counts. Alternative predictions for one sequence remain correlated evidence.

PDB-IHM archives integrative/hybrid structural models with representations and restraints and is unified with PDB infrastructure. Link primary NMR, EM, scattering or other measurements to their own archives. Record model representation, multiple states, resolution/precision, restraint uncertainty and the data used in fitting versus validation.

Purely computational models without the relevant integrative evidence belong with ModelArchive/prediction interpretation.

Return an evidence chain: primary observations → processing/restraints → sampling/model generation → fitting or selection → validation. Flag reused data and priors. No static conformer list or deposited ensemble establishes experimental conformer populations or physical transition kinetics unless its derivation supports that statement. Route MD-specific comparability questions to md-protocol-evidence.

## Applying the evidence to the requested task

A provenance-chain audit may finish with explicit missing processing, fitting or validation links. Do not require a new ensemble fit to report those links, or infer measured populations from a deposited conformer count.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/solution-ensemble-evidence.md)
