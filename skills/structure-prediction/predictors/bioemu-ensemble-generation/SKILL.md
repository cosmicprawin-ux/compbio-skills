---
name: bioemu-ensemble-generation
description: "Generate or review BioEmu-v1 backbone ensembles with explicit MSA/embedding cache, filtering and sample-count provenance."
---

# BioEmu-v1 monomer ensembles

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

Protein sequence, single-sequence FASTA or documented query-first A3M, checkpoint, embeddings/cache, number of samples and physicality/steering settings supported by that release.

1. Verify the model/version and compatible PyTorch/JAX environment, AF2 weights and sequence-bound embedding cache.
2. Stage expensive alignment/embedding work and declare any public MSA service use. Separate original BioEmu-v1 options from newer releases.
3. Sample in a new directory for a changed checkpoint/protocol; preserve requested, generated, filtered and retained counts plus seed/settings.
4. Read topology/FASTA/XTC together, check finite positions and residue identities, and report descriptive ensemble measures with explicit length units.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/bioemu-ensemble-generation.md) for architecture, release differences, examples and the tested boundary.

The retained package version was BioEmu 1.4.1; the reviewed ten-sample chignolin artifacts used the bioemu-v1.1 checkpoint. Keep package and checkpoint identifiers separate. Their archived topology/trajectory review checked RMSD against an independent numerical calculation and did not establish equilibrium calibration.

Unranked samples should not acquire fabricated confidence ranks. Do not estimate kinetics from file order. Physicality filtering/steering changes the retained distribution; neither a small sample nor a passing readback validates equilibrium calibration.

## Additional decision checks

- For ensemble qc, clustering and sample semantics, read [public source metadata](../../../../citations/by-skill/bioemu-ensemble-generation.md). Bind ensemble members to model/mode, conditioning, cache and sample identities.

These checks preserve the original native/evidence scope.

## Practical contract and result

Read sequence.fasta, topology.pdb and samples.xtc together; preserve batch NPZ and filtering/steering records when present. The source-backed example targets an output directory for a fixed sequence/checkpoint/protocol, not a new confidence rank. Return requested/generated/filtered/retained counts, topology/sequence mapping, sample IDs, units and descriptive ensemble measures. The retained BioEmu 1.4.1 native record and ten-sample chignolin RMSD readback qualify those artifacts only; sample order supplies no kinetics.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/bioemu-ensemble-generation.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bioemu-ensemble-generation.md)
