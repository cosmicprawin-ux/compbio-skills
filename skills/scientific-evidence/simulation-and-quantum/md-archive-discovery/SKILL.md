---
name: md-archive-discovery
description: "Choose MD catalogues and repositories and trace underlying simulations across MDverse, MDRepo and MDDB/MDposit without inflating independent evidence."
---

# Md Archive Discovery

Use this skill to find the appropriate molecular dynamics archive family or establish provenance of deposited simulations. Read [resource-selection.md](../../../../references/guide-24acfc6374291dec.md) and the applicable source records.

MDverse is a catalogue/index of simulations across external providers. Its dataset/file/structure/trajectory counts describe indexed objects and source coverage at a particular date. They are not independent protein experiments. MDRepo is a simulation warehouse and includes imports from ATLAS and GPCRmd.

MDDB/MDposit concerns a federated biosimulation repository infrastructure; distinguish project descriptions, individual nodes, API documentation and actual record metadata.

Trace each candidate to the generating study or simulation campaign. Preserve original provider/accession, DOI, imported record linkout, simulation identifier, originating structure, exact protein sequence/construct, conditions and trajectory identity. A copied archive, mirror, search hit or imported trajectory is a provenance edge rather than a new observation.

Do not deduplicate only by filename: files can be renamed, re-encoded or split.

Return a source graph with original simulation, derived analyses, mirrors/imports and index records. Distinguish reproducibility of the archived protocol from validity of the physical model. Archive existence or calculation completeness does not establish agreement with experiment.

The MDRepo paper explicitly permits incomplete metadata, so accepted deposition, file-hash checks or standard RMSD/RMSF processing do not certify protocol reproducibility. Preserve missing fields and limit reuse accordingly.

For access interpretation, distinguish public documentation, publicly downloadable records and registration-restricted services. Historical paper statements about access are time-stamped evidence. Current API documentation is not a successful live API check. Do not use the documentation task as permission for bulk trajectory downloads.

For cross-system comparability, sampling and force-field interpretation use md-protocol-evidence. Crosslink quantitative binding/stability measurements to their assay sources. Report usable independent systems only after source overlap, homology, constructs, conditions and required labels have been examined; do not make project readiness claims from headline archive size.

## Applying the evidence to the requested task

A catalogue/index result is a valid discovery artifact when it records source/identity limits. Downloading trajectories, checking protocol comparability and claiming independent usable systems are separate operations with separate evidence needs.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-archive-discovery.md)
