---
name: enzyme-substrate-prediction-benchmark
description: "Use when selecting or auditing enzyme-substrate kinetic predictors such as CatPred, CataPro or EnzGFM, including endpoint definitions and leakage controls."
---

# PLM enzyme parameter prediction

Require the exact predictor-input sequence and variant, the assayed construct sequence or its unresolved identity, substrate chemical identity including stereochemistry, organism/construct, endpoint, relation, original units, assay conditions, publication and experiment IDs. Map precursor/mature processing, tags and substitutions explicitly when relevant; do not silently trim or substitute a canonical sequence for the measured construct. Missing context remains unknown. Reject bool/nonfinite numbers and empty metadata; do not fill conditions from a different experiment.

Keep kcat (turnover per active-enzyme amount), Km (concentration) and Ki (inhibition-model dependent concentration) distinct. kcat/Km is a paired efficiency target with its own units; independently collected kcat and Km are not a measured ratio. Km is not generally Kd and IC50 is not generally Ki.

Choose the predictor by its actual input/output contract. CatPred covers kinetic targets and uncertainty: its kcat input uses the reactant-set SMILES, whereas Km/Ki use the corresponding substrate/inhibitor identity. CataPro combines a single substrate with specific ProtT5/MolT5 embeddings and MACCS fingerprints; EnzGFM has enzyme-specific hybrid pretraining. Record label aggregation separately: CatPred retains maximum kcat and geometric-mean Km/Ki for repeated sequence/chemical inputs; CataPro retains maximum kcat and minimum Km. These collapsed targets do not restore missing assay conditions or establish a same-assay measured kcat/Km. Read the captured model reference before adapting any implementation. Published scores are not local accuracy evidence.

Audit overlapping database/paper records before splitting. Preserve replicate rows but group the same biological measurement. Choose protein-family, compound-scaffold and publication holdouts to match intended deployment; audit intersections explicitly. A protein-only split does not prove new-chemistry generalization. Fit transforms using train only. Report cleaned rows, unique pairs, families, scaffolds, papers and test-label coverage, rather than headline database size.

Compare a frozen-feature regularized baseline, sequence-only, substrate-only and combined models on identical protected splits. Report MAE/RMSE in declared units or log units, correlation with sample count, calibration/coverage where valid, and errors across family/substrate novelty. Never infer confidence from an uncalibrated ensemble alone. Stop prediction claims when endpoint/context or independence cannot be established.

## Evidence and qualification

Read [public source metadata](../../../../citations/by-skill/enzyme-substrate-prediction-benchmark.md) for captured references and tool-specific limits. Local checks are recorded in the separate execution profile; native numerical controls do not establish model accuracy.

## Practical contract and result

When reporting a predictor comparison, keep a row-level endpoint/condition ledger and a model-input ledger: CatPred, CataPro and EnzGFM do not share interchangeable feature/backbone contracts. CataPro requires its declared protein/substrate feature and fingerprint recipes, including specified ProtT5/MolT5 assets. Report which sources/conditions remain unknown and the post-filter independent groups. A synthetic ridge or irreversible single-substrate depletion illustrative case establishes mechanics only; it cannot qualify enzyme-model accuracy.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/enzyme-substrate-prediction-benchmark.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/enzyme-substrate-prediction-benchmark.md)
