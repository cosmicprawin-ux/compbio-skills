---
name: prediction-output-review
description: "Verify chain identities, expected components, and sample-matched confidence artifacts in existing Boltz-2 and Chai-1 structure outputs."
---

# Review existing structure prediction files

1. Establish the predictor and release, input case, rank, and native sample index from the run receipt. Match the coordinate digest and use that sample index for every confidence sidecar.
2. Read protein label and author chain namespaces and compare the coordinate sequence to the submitted input. Map ions and ligand components to the requested chains using available identity and element information. Use bonds, stereochemistry, and an explicit atom map if atom-level identity is needed.
3. Report per-residue, aggregate, interface, and pairwise confidence from the file that documents each field. Keep the field names and scales as recorded by the producing tool. For a public repackaged coordinate file with a B-factor column and limited provenance, report the field and available files.
4. Reject samples whose coordinate, expected chain, or sidecar disagree. Record the particular missing or incompatible artifact.

## Additional decision checks

- For broader input chemistry/stoichiometry and output pairing, read [public source metadata](../../../../citations/by-skill/prediction-output-review.md). Bind input constructs, copies, ligand states and ions to actual output components using tool-specific chain/token/atom mappings.

Normalize element-symbol case when counting components (for example Na versus NA) without relabeling underlying chemistry. If only a repackaged public PDB is available, report its B-factor numeric field and absent native sidecars; do not invent native confidence provenance. Return exact mismatched/missing artifacts while preserving any valid partial coordinate inventory.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/prediction-output-review.md)
