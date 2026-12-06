---
name: md-protocol-evidence
description: "Assess comparability and evidence limits of ATLAS, GPCRmd, MemProtMD and NMRlipids/FAIRMD Lipids simulation records and derived observables."
---

# Md Protocol Evidence

Use this skill when interpreting archived MD trajectories, reported flexibility or membrane simulation analyses. Read [resource-selection.md](../../../../references/guide-be884359ece904b0.md) and source locators for the relevant family. This skill evaluates scientific metadata; it does not execute MD or validate an engine installation.

ATLAS standardizes all-atom protein simulations and analyses; keep its protocol/release and replicate identities. GPCRmd specializes in GPCR simulations; preserve receptor identity, construct, state, ligand, partners, membrane and protocol. MemProtMD provides membrane-embedded simulation context; distinguish coarse-grained/all-atom representation and any conversion or equilibration.

Its published workflow uses coarse-grained production and backmapping; atomistic coordinates obtained by backmapping do not establish an atomistic production trajectory. NMRlipids now presents FAIRMD Lipids, an overlay catalogue linking simulation data, metadata and comparisons with experiment. Preserve the original trajectory DOI and experimental comparison source.

For every comparison record topology/atom ordering, molecular composition/protonation, force-field and water/lipid model versions, engine/integrator, timestep and constraints, temperature/pressure and coupling, ensemble, box/PBC handling, solvent/ions, initialization, equilibration removal, production interval, save interval, replicas and analysis definitions.

If these are absent, report a comparability gap instead of inventing defaults.

Frames from one trajectory are correlated; replicas share systems and modelling assumptions. Specify system-level and sequence/family grouping before evaluation. Account for autocorrelation and effective sampling when making uncertainty claims. RMSF depends on alignment, selected atoms, sampled interval and protocol.

Crystallographic B-factors, MD RMSF, NMR order parameters and AlphaFold confidence are different quantities.

A simulated ensemble is a model-conditioned sample, not an experimental ensemble by deposition alone. Agreement with an observable requires its forward model, experimental conditions, uncertainty and validation independence. Fitting/reweighting and evaluation against the same observable are not independent validation. Force-field parameters and their predicted observables are model outputs, not measured truth.

Return a protocol compatibility table, source-overlap grouping, observable definitions and qualified conclusions. Route thermodynamic free energy conventions to thermophysical-reference-evidence; source discovery/duplicate imports to md-archive-discovery.

## Applying the evidence to the requested task

For a metadata-only comparison, return known protocol agreements and unresolved fields without pretending the trajectories were processed. Uncertainty or agreement-with-experiment claims need the actual sampling/forward-model evidence; metadata review alone does not supply it.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-protocol-evidence.md)
