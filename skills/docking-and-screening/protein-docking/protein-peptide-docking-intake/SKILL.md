---
name: protein-peptide-docking-intake
description: "Verify receptor and peptide roles and known-site evidence for protein–peptide docking, and associate HADDOCK3 outputs with the correct native reference and scores."
---

# Review protein–peptide docking inputs

Bind each component to its structure accession, deposited model and author/label chain namespace. Match receptor and peptide sequences and record bound versus separate receptor roles; a chain ID can occur in multiple entries. Record peptide termini/modifications, construct, missing regions and intended receptor conformation. Keep one source-to-derived role/chain map for coordinates, restraints and the evaluation reference.

Mark binding-site evidence as defined, uncertain or unavailable, and record the initial relative pose and peptide conformation. A native-complex reference supports only the receptor/peptide/interface it actually contains. For a separate receptor, keep missing/shared residues and the full-reference contact denominator visible.

Choose broad/global sampling when the site is unknown. Describe local refinement as conditional on selected starting poses/site evidence and record peptide flexibility, candidate generation, refinement-stage selection, scoring and ranking separately (SD-23). Known-site redocking, a stable MD refinement or a generative pose is not experimental binding or successful blind site discovery.

When reading HADDOCK3 results, discover emitted CAPRI module directories by module name rather than assuming numeric padding. Use the same explicit chain map for input files, restraints and CAPRI reference. Reopen CAPRI-linked poses and verify partner sequences/identities. If reference_fname is omitted, the documented caprieval fallback uses the best-scoring model as reference; those comparisons do not measure experimental accuracy. Report the native HADDOCK rank-one result separately from the retrospective best DockQ; preserve Fnat, iRMSD/lRMSD, units, reference and contact denominators.

For a HADDOCK workflow, declare bound versus unbound receptor state, peptide conformation, chain mapping and site/restraint information before comparison. Retained/omitted ions, waters and cofactors can change the physical task. Strong prior site/pose information makes a protocol different from blind docking. Pose generation/refinement and a confidence score do not establish docking accuracy; preserve poor poses and assess with an appropriate independent reference when available.

Return receptor/peptide/reference identities and role map, site/restraint provenance, construct/state assumptions, the chosen search/refinement scope, and pose-level scores/reference metrics with unresolved coverage. Exact CNS compatibility/launch commands remain execution-profile concerns and do not block an input-only scientific review.

HADDOCK3 known-site32-rigid/four-refined4Q5U/4BW7 cases with poor DockQ and protein-only preparation; no blind site discovery, general modified-peptide chemistry or experimental binding qualification.

## Release-sensitive decision checks

Pin the HADDOCK3 release and resolved workflow modules before reusing a restrained-docking setup. The 2026.11.0 release changes automatic topology generation defaults, stops on input residue insertion codes, and fixes mdref/mdscoring timestep use and multi-model reference handling. Preserve the biological author/label/insertion-code mapping while making any compatible derived numbering; do not silently discard residues or interpret automatic topology generation as chemistry validation. The 2026-09 replica-seed fix, 2026-10 contact-restraint correction and earlier ranking fixes also matter for older replica/score receipts. Retain previous outputs under their producing release; a migration requires a new bounded input/restraint/output check, not relabeling the old illustrative case.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-peptide-docking-intake.md)
