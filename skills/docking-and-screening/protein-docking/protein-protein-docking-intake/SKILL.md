---
name: protein-protein-docking-intake
description: "Use before restrained or unrestrained protein-protein docking when peptide-refinement evidence is insufficient."
---

# Review protein-protein docking inputs and scope

## Decision procedure

Identify the biological assembly, stoichiometry, partner constructs, flexible/missing interfaces, protonation and retained components. Record whether interface residues, restraints, templates or the starting pose use prior interaction knowledge. Separate global search from known-site refinement.

Choose a protocol supporting the partners and their chemistry, with declared sampling, seeds, restraints, scoring and clustering. Preserve all attempts and failures. For validation require matched constructs, receptor/partner mapping, interface/ligand RMSD and contact metrics with an independent reference and explicit alignment.

The existing 4Q5U/4BW7 peptide workflows are reusable preparation/refinement examples, not validation of blind full-protein docking. This entry is source-backed intake guidance with request illustrative case; no new native protein-protein search or binding accuracy is claimed.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://www.bonvinlab.org/haddock3/](https://www.bonvinlab.org/haddock3/)
- [https://docs.rosettacommons.org/docs/latest/application_documentation/docking/docking-protocol](https://docs.rosettacommons.org/docs/latest/application_documentation/docking/docking-protocol)

Source-backed intake/request-illustrative case guidance; earlier peptide refinement is not native blind full-protein docking or interaction validation.

## Release-sensitive decision checks

Pin the HADDOCK3 release and resolved workflow modules before reusing a restrained-docking setup. The 2026.11.0 release changes automatic topology generation defaults, stops on input residue insertion codes, and fixes mdref/mdscoring timestep use and multi-model reference handling.

Preserve the biological author/label/insertion-code mapping while making any compatible derived numbering; do not silently discard residues or interpret automatic topology generation as chemistry validation. The 2026-09 replica-seed fix, 2026-10 contact-restraint correction and earlier ranking fixes also matter for older replica/score receipts.

Retain previous outputs under their producing release; a migration requires a new bounded input/restraint/output check, not relabeling the old illustrative case.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-protein-docking-intake.md)
