---
name: rfdiffusion2-active-site-design
description: "Prepare RFdiffusion2 atom-level motif and ligand constraints with versioned mappings and explicit downstream sequence-design checks."
---

# RFdiffusion2 atom-level active-site scaffolding

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Versioned atom/residue motif descriptions, ligand context, input PDB/chemical identities, container/checkpoint resources and design/inference configuration.

1. Represent fixed catalytic/binding atoms with the exact chain, residue and atom selectors supported by the pinned release.
2. Check whether constraints are residue-indexed or atom-level/unindexed, and retain mappings into each generated backbone.
3. Review installation/container dependencies before execution; setup scripts can download large containers and third-party weights, so do not run setup merely to read an example.
4. Inspect design PDB/.trb and pipeline metrics; preserve motifs through LigandMPNN and evaluate sequence/refolding and local active-site geometry separately.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/rfdiffusion2-active-site-design.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Geometry and self-consistency checks do not establish catalysis.

## Additional decision checks

- For ligand/atom-conditioned design modes, read [public source metadata](../../../../citations/by-skill/rfdiffusion2-active-site-design.md). Match ligand/atom-conditioned design mode to its released checkpoint and supported chemical selectors.

These checks preserve the original native/evidence scope.

## Pinned release source

These release-specific decisions do not establish an installed or tested runtime.

## Practical contract and result

In the pinned RFdiffusion2 overview (d365cbf4db3958814a9f8e4f6f94fa309dfebc2b), active sites can comprise disconnected atom groups, including residues whose sequence indices are unspecified. The ORI token specifies the desired scaffold center of mass; it is not a catalytic residue identity. The release assigns unindexed motif residues to generated backbone positions by a greedy nearest-Cα mapping. Retain that map and measure motif geometry before and after RF all-atom idealization and LigandMPNN packing, which can each alter the supplied atom configuration; fixed sequence alone does not prove fixed active-site geometry. Preserve the mapping from every supplied atom group into generated output. This enzyme-scaffolding mode must not be replaced silently by RFdiffusion1 contig flags or an unconditional checkpoint. The overview recommends original RFdiffusion for binder design in that release; treat this as release-specific task guidance.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/rfdiffusion2-active-site-design.md) records changes and actual inspected sources; the public citation page supplies source context.

## Release-sensitive decision checks

RFdiffusion3 in RosettaCommons Foundry is an optional all-atom constrained-design route available before this review cutoff; it uses its own model registry, input schema, atom mappings and conditioning. Compare suitability for the requested motif/ligand task before selecting it. Preserve the earlier RFdiffusion 1/2 protocol and checkpoint for reproducibility and its established task; RFD3 is not a drop-in set of Hydra flags, nor evidence that an old valid design is obsolete. Bind the resolved checkpoint rather than a moving latest alias, and retain separate sequence-design/refolding/functional-evidence checks.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rfdiffusion2-active-site-design.md)
