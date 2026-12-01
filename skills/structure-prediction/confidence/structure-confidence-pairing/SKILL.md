---
name: structure-confidence-pairing
description: "Pair confidence artifacts with the exact predicted sample, then review region-level uncertainty and task-specific benchmark claims."
---

# Pair structure confidence with its coordinate sample

1. Bind the coordinate file, full confidence sidecar and summary to the same tool, state, seed, and sample. Compare the actual atom chain order and token chain inventory before reading numerical scores.
2. Check the indexing and units for each field. Preserve directional PAE and its row and column identities. Record the source of pLDDT, especially when a model exporter also writes confidence into a coordinate field.
3. If a public database returns metadata without coordinate or confidence bytes, record which files were accessible. Preserve the download status alongside the metadata and keep file verification tied to the files actually read.

## Additional native readback lessons

The archived Chai rank-one prediction can be model_idx_2; pair files by actual model index, not ranking position. AF3/Boltz/Chai scores retain their native meanings and chain axes.

The checked ESMFold2 exporter writes 0..1 pLDDT directly into PDB B-factor fields. Preserve original coordinates/confidence and label any separately generated 0..100 visualization copy. Check the known exporter/tensor units before applying familiar plotting thresholds.

## Additional decision checks

- For structure/ligand comparison and confidence calibration, read [public source metadata](../../../../citations/by-skill/structure-confidence-pairing.md). Compare matched constructs, compositions and resolved atom/residue masks under a declared fit.

## Paper-grounded decision extension

- **SC-P1**: Inspect confidence of the actual region and relative domain placement; preserve uncertain segments and check any experimental constraints. Treat even high local confidence as fallible. The paper pocket cohorts and pLDDT90 partition are study-specific, not universal cutoffs or transferable cross-model calibration.
- **SC-P2**: Separate the model-ranked candidate from an oracle selected using experimental reference RMSD. Match target task, sample budget, alignment/mask and evaluation definition before comparing scores. FoldBench rankings and LRMSD/LDDT-PLI thresholds describe its dated versions/tasks; they are not universal ligand correctness or affinity rules.
- **SC-P3**: Retain checkpoint/commit, search/template provenance, cutoff and protein-plus-ligand similarity definitions; interpret the corresponding task/subset rather than an aggregate winner. The source compares named releases; its filters are reproducibility details rather than eligibility rules for every biological task.

Consult [source-located decisions](../../../../references/guide-7cd2ee9dac6986bd.md) when applying these branches. [public source metadata](../../../../citations/by-skill/structure-confidence-pairing.md) preserves the original independent readback and negative scope. Source-context review does not qualify a different implementation or establish scientific performance.

Return the coordinate/sidecar identity audit and requested region-level confidence interpretation. A public database metadata record can be reported when coordinate/PAE retrieval failed, with the failed status intact; it is not file verification. Raw exporter units, directional PAE, region uncertainty, model ranking/oracle distinction and release/task-specific benchmark scope remain separate.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/structure-confidence-pairing.md)
