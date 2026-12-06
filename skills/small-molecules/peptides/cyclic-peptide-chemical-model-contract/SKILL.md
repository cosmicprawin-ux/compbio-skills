---
name: cyclic-peptide-chemical-model-contract
description: "Preserve cyclic and noncanonical peptide chemistry and evaluate PeptideCLM inputs, labels and generalization."
---

Use for chemically modified or cyclic peptides when residue strings cannot preserve the intended molecular graph, or when evaluating PeptideCLM.

This extends peptide database curation into model-input and evaluation contracts.

## Procedure
1. Retain the original drawing/SMILES. Parse and sanitize a copy; inspect atom count, molecular formula, charge, fragments, all closure bonds and stereocenters.
   A canonical isomeric SMILES is a normalization aid, not proof that original stereo was known.
   Distinguish unassigned centers, L/D epimers, cis/trans amide states, N-methylation, disulfide versus head-to-tail and sidechain cyclization.
   Ring digits are serialization labels, not residue identity. Do not turn undefined stereo into an arbitrary enantiomer.
2. Resolve atom/residue mapping explicitly. A cyclic rotation of residue numbering is the same connected structure; reverse order need not be.
   Strip salts only under a declared policy while retaining the source form. Do not neutralize structures silently.
   Keep protonation/tautomer alternatives and pH assumptions linked, and separate covalent parent identity from assayed formulation.
3. For model use, pin PeptideCLM model revision and its own tokenizer. Audit vocabulary coverage, unknown tokens, maximum input length, truncation and stereochemistry/ring syntax retention.
   Use the released chemical-string encoding, not an ordinary amino-acid PLM alphabet. Compare encoded variants and randomized SMILES only with a declared augmentation policy.
   Keep all serializations of one structure in one split.
4. Before model execution or reproducing published model claims, read the exact release README/model card and primary paper. A chemistry-only inspection uses the approved graph contract above.
   PeptideCLM original and PeptideCLM2 are existing methods; architecture, pretraining mixture, property endpoint and evaluation must be attributed to the specific release.
   The acquired bioRxiv metadata connects versions1–5 to DOI10.1021/acs.jcim.6c00652; version1 is titled PeptideMTR while versions2–5 use the final title.

The separately acquired PMC preprint supplies bounded methods evidence; publication metadata alone remains insufficient for method or benchmark appraisal.
   The available original author preprint v2 reports a custom 586-token tokenizer, PAMPA-only selection, exclusion of flagged -10 observations, and six-cluster holdout evaluation; preserve these choices when reproducing that version.

A new benchmark should retain the censoring information and justify exclusions. The pinned original README warns that its custom tokenizer was not ported to Hugging Face.
   The retrieved PeptideCLM-2 model card self-labels PeptideMTR/forthcoming.

The newer pinned release README supplies suite-level context, but the exact card/checkpoint/tokenizer association remains unverified; do not infer compatibility from its repository name alone.

No model weights or inference are included in this skill's checks.
5. For benchmarking, build leakage-resistant partitions by chemical identity first, then scaffold/backbone, analog series and literature/assay source as needed.
   Predefine partition construction without test labels and fit learned normalization on training data only. Record any use of unlabelled test structures in representation/PCA/clustering.
   A random split or many conformers/SMILES of one peptide does not establish extrapolation to new independent chemistry. Audit whether benchmarks entered pretraining/fine-tuning; if membership is unknown report it.
6. For label/evaluation tasks, keep PAMPA Pe, cell-based Papp, efflux ratios and uptake/penetration assays distinct. Do not use an unknown log transform or pooled direction as a numeric label.
   Treat limits as censored and report matched subsets.
   Compare simple physicochemical baselines under the same split; report MAE/RMSE, rank metrics and intervals at the independent peptide/series/source level, calibration and out-of-domain flags.

## Stop and checks
Reject invalid valence, empty chemical identity, missing closure and inconsistent mapping for the chemical artifact.

Before numeric-label evaluation reject boolean/nonfinite labels or unresolved endpoint direction; before model use resolve tokenizer changes and modification support.

Unknown assay conditions remain unknown; they are not automatically matched.

Inspect stereoisomer negative controls and canonicalization invariance. Native RDKit checks here validate small graph contracts only, not permeability or PeptideCLM accuracy.

## Evidence and execution

For reuse of the original PeptideCLM pretraining data, record the exact Zenodo14194469 release: the inspected official README identifies correctedv1.1 and reports incorrect cyclic ring-closure numbering in the first version.

Verify graph/ring parsing for the selected release rather than treating the known-bad release as a trusted chemical source.

This version-specific warning does not require a bulk download or training run.

For PeptideCLM2, identify the specific MLM, MTR or hybrid variant and its own tokenizer/configuration.

The inspected primary preprint describes raw SMILES input even for MTR99: descriptor targets belong to pretraining, not an additional99-value inference input.

Its reported405-token k-mer vocabulary(maximum6characters) is distinct from the original586-token scheme; verify actual checkpoint/tokenizer bytes instead of enforcing a paper count on an uninspected release.

The tokenizer segments one SMILES serialization, whereas Morgan/RDKit fingerprints enumerate graph features.

For property prediction distinguish a trained task-specific head/full finetuning from frozen pooled embeddings paired with a separately trained downstream estimator.

A pretrained embedding or descriptor pretraining head alone is not a calibrated permeability predictor. Preserve augmentation/canonicalization and split roles.

The paper's canonical-SMILES overlap audit does not certify analog independence or an overlap-free new benchmark. Exact card/checkpoint association, weight terms and current runtime remain unverified.

[Release/version evidence and unresolved scope](../../../../references/guide-8046da1029ac006c.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/cyclic-peptide-chemical-model-contract.md)
