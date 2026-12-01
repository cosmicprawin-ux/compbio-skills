---
name: chai1-prediction-workflow
description: "Prepare Chai-1 entity inputs and pair native prediction indexes with their exact scores and chemical inventory."
---

# Chai-1 complex prediction

Chai FASTA-style typed entity records, molecular descriptions, optional provided MSA/templates and experimental restraints supported by the installed release.

1. Build typed entity records with unique names and verified sequences or chemical descriptions.
2. Declare local single-sequence, supplied-alignment or retrieval settings; record any network/sequence-sharing dependency before execution.
3. Run the matching local CLI/SDK with existing assets in a fresh output directory and preserve run metadata.
4. Match pred.model_idx_N.cif to scores.model_idx_N.npz. Rank using the recorded aggregate_score, preserving the distinction between rank one and model index zero.

The [pinned inference example](https://github.com/chaidiscovery/chai-lab/blob/27e6055bed9e2abeb455674108aaec453a42d84e/examples/predict_structure.py) returns `candidates.cif_paths` and corresponding `candidates.ranking_data`, with score files such as `scores.model_idx_2.npz`. Preserve this index association when selecting by aggregate score. For supplied MSAs, the [native aligned.pqt guide](https://github.com/chaidiscovery/chai-lab/blob/27e6055bed9e2abeb455674108aaec453a42d84e/examples/msas/README.md) requires query-first rows and sequence/source_database/pairing_key/comment columns. Database identity is featurized, so relabeling its source changes the model input. Pairing keys and per-sequence hash filenames must match the actual construct.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/chai1-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

Earlier native Chai-1 inference plus fresh SLC6A8 coordinate and same-index score readback.

Native mmCIF ligand names can be generic; inspect chemistry and element inventories. Confidence fields are not cross-calibrated with AF3/Boltz.

Retain actual model_idx_N with the selected rank and native aggregate_score; rank one need not be index zero. Return typed input/chemical inventory and sample-indexed CIF/NPZ receipt. Generic ligand names require graph/element/atom-map review at the identity level the task needs.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/chai1-prediction-workflow.md)
