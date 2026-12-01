# Workflow maps

Choose a scientific task, check the inputs, and read the applicable method. Execution procedures and site profiles are owned by [CompBio Agent](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md).

[MD task index](MD_TASK_INDEX.md) · [Complete scientific tree](TREE.md)

- [Review existing papers or scientific evidence](#review-existing-evidence)
- [Identify an MD stage or recover a continuation](#md-stage-or-restart)
- [Prepare a complete complex or membrane system](#prepare-complete-md-system)
- [Review trajectories, replicas or residue networks](#review-trajectory-or-network)
- [Audit alchemical, BAR/MBAR or endpoint-binding evidence](#audit-free-energy-data)
- [Review observables or refine a sampled ensemble](#fit-observables-or-refine-ensemble)
- [Choose and review a structure-prediction task](#predict-or-review-structure)
- [Carry a protein design through its identity handoffs](#design-backbone-and-sequence)
- [Prepare or review docking evidence](#review-docking-artifacts)
- [Map antibody domains and review structural evidence](#review-antibody-workflow)
- [Select and audit protein-model representations](#extract-protein-model-features)
- [Adapt or check continuation of a protein model](#adapt-or-resume-protein-model)
- [Curate kinetic evidence or review enzyme prediction](#curate-or-model-enzyme-kinetics)
- [Carry bulk RNA-seq from input audit to a declared comparison](#bulk-rnaseq-handoff)
- [Audit single-cell counts, correction and representations](#single-cell-input-and-representation)
- [Choose a donor-aware single-cell comparison](#single-cell-replicate-comparison)
- [Choose RNA format, secondary-structure or embedding work](#rna-format-structure-or-embedding)
- [Assemble assay and ADMET evidence for a research decision](#review-assays-and-lead-evidence)
- [Review target engagement and induced proximity](#review-target-engagement-or-proximity)
- [Collect a bounded set of scientific source records](#collect-bounded-source-records)

<a id="review-existing-evidence"></a>
## Review existing papers or scientific evidence

The deliverable is an evidence review or a checked interpretation of supplied material.

**Scientific choices:** [scientific-citation-lookup](skills/scientific-evidence/citations-and-memory/scientific-citation-lookup/SKILL.md), [citation-relevance](skills/scientific-evidence/citations-and-memory/citation-relevance/SKILL.md), [database-evidence-integration](skills/scientific-evidence/database-integration/database-evidence-integration/SKILL.md)

- Locate and verify a supplied source passage: [scientific-citation-lookup](skills/scientific-evidence/citations-and-memory/scientific-citation-lookup/SKILL.md), [citation-relevance](skills/scientific-evidence/citations-and-memory/citation-relevance/SKILL.md)
- Reconcile observations across existing records: [database-evidence-integration](skills/scientific-evidence/database-integration/database-evidence-integration/SKILL.md)

**Evidence to retain:** Exact source edition and inspected passage/row; Claim supported, qualified or unsupported, with unresolved context.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#review-existing-evidence)


<a id="md-stage-or-restart"></a>
## Identify an MD stage or recover a continuation

Existing MD files/logs must be assigned to the right engine, stage or restart.

**Scientific choices:** [md-stage-intake](skills/molecular-dynamics/02-run-or-resume/md-stage-intake/SKILL.md), [gromacs-continuation](skills/molecular-dynamics/02-run-or-resume/gromacs-continuation/SKILL.md), [amber-restart](skills/molecular-dynamics/02-run-or-resume/amber-restart/SKILL.md), [namd-restart](skills/molecular-dynamics/02-run-or-resume/namd-restart/SKILL.md)

- GROMACS checkpoint continuation: [gromacs-continuation](skills/molecular-dynamics/02-run-or-resume/gromacs-continuation/SKILL.md)
- Amber restart: [amber-restart](skills/molecular-dynamics/02-run-or-resume/amber-restart/SKILL.md)
- NAMD restart: [namd-restart](skills/molecular-dynamics/02-run-or-resume/namd-restart/SKILL.md)

**Evidence to retain:** Producing topology/run identity and requested stage; Matched state/checkpoint/log artifacts and preserved failed attempts.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#md-stage-or-restart)


<a id="prepare-complete-md-system"></a>
## Prepare a complete complex or membrane system

A composition/parameter handoff is needed before native construction or relaxation.

**Scientific choices:** [complete-complex-parameter-compatibility](skills/molecular-dynamics/01-prepare-system/complete-complex-parameter-compatibility/SKILL.md), [complex-preparation-native-handoff](skills/molecular-dynamics/01-prepare-system/complex-preparation-native-handoff/SKILL.md), [membrane-protein-orientation-intake](skills/molecular-dynamics/01-prepare-system/membrane-protein-orientation-intake/SKILL.md), [membrane-protein-bilayer-construction](skills/molecular-dynamics/01-prepare-system/membrane-protein-bilayer-construction/SKILL.md)

- Complete soluble complex: [complete-complex-parameter-compatibility](skills/molecular-dynamics/01-prepare-system/complete-complex-parameter-compatibility/SKILL.md), [complex-preparation-native-handoff](skills/molecular-dynamics/01-prepare-system/complex-preparation-native-handoff/SKILL.md)
- Membrane orientation and construction: [membrane-protein-orientation-intake](skills/molecular-dynamics/01-prepare-system/membrane-protein-orientation-intake/SKILL.md), [membrane-protein-bilayer-construction](skills/molecular-dynamics/01-prepare-system/membrane-protein-bilayer-construction/SKILL.md)

**Evidence to retain:** Retained components, chemical states, atom/residue maps and parameter versions; Stage-bound topology/coordinates, box, counts, charge and unresolved assignments.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#prepare-complete-md-system)


<a id="review-trajectory-or-network"></a>
## Review trajectories, replicas or residue networks

Supplied topology/trajectory artifacts need physical-identity and observable review.

**Scientific choices:** [trajectory-analysis](skills/molecular-dynamics/03-analyze-trajectories/trajectory-analysis/SKILL.md), [md-replica-uncertainty](skills/molecular-dynamics/06-validate-and-compare/md-replica-uncertainty/SKILL.md), [residue-network-construction](skills/molecular-dynamics/03-analyze-trajectories/residue-network-construction/SKILL.md), [allosteric-network-comparison](skills/molecular-dynamics/03-analyze-trajectories/allosteric-network-comparison/SKILL.md)

- Trajectory identity and observable uncertainty: [trajectory-analysis](skills/molecular-dynamics/03-analyze-trajectories/trajectory-analysis/SKILL.md), [md-replica-uncertainty](skills/molecular-dynamics/06-validate-and-compare/md-replica-uncertainty/SKILL.md)
- Residue network comparison requested: [residue-network-construction](skills/molecular-dynamics/03-analyze-trajectories/residue-network-construction/SKILL.md), [allosteric-network-comparison](skills/molecular-dynamics/03-analyze-trajectories/allosteric-network-comparison/SKILL.md)

**Evidence to retain:** Topology/atom order, frame/segment/time identities and actual observable settings; Replica/selection provenance and checked outputs, with unperformed scientific checks.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#review-trajectory-or-network)


<a id="audit-free-energy-data"></a>
## Audit alchemical, BAR/MBAR or endpoint-binding evidence

Existing energy/work/window artifacts need estimator, sign, support and cycle review.

**Scientific choices:** [alchemical-free-energy-setup](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/alchemical-free-energy-setup/SKILL.md), [free-energy-bar-audit](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/free-energy-bar-audit/SKILL.md), [relative-binding-cycle-validation](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/relative-binding-cycle-validation/SKILL.md), [endpoint-mmpbsa-mmgbsa-review](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/endpoint-mmpbsa-mmgbsa-review/SKILL.md)

- Set up or audit chemical-state/cycle identities: [alchemical-free-energy-setup](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/alchemical-free-energy-setup/SKILL.md), [relative-binding-cycle-validation](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/relative-binding-cycle-validation/SKILL.md)
- Inspect estimator inputs and diagnostics: [free-energy-bar-audit](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/free-energy-bar-audit/SKILL.md)
- The requested operation is an MM/PBSA or MM/GBSA endpoint calculation/review: [endpoint-mmpbsa-mmgbsa-review](skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/endpoint-mmpbsa-mmgbsa-review/SKILL.md)

**Evidence to retain:** State/leg/repeat roles, Hamiltonians, units, temperature and retained sample indices; Signed estimates, uncertainties, missing data and separate arithmetic/sampling decisions.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#audit-free-energy-data)


<a id="fit-observables-or-refine-ensemble"></a>
## Review observables or refine a sampled ensemble

Experimental observables and model/ensemble predictions must be paired before interpretation or reweighting.

**Scientific choices:** [experimental-ensemble-backcalculation](skills/experimental-biophysics/ensembles/experimental-ensemble-backcalculation/SKILL.md), [saxs-fit-review](skills/experimental-biophysics/scattering/saxs-fit-review/SKILL.md), [bayesian-ensemble-refinement](skills/molecular-dynamics/05-interpret-results/bayesian-ensemble-refinement/SKILL.md)

- Review a supplied SAXS fit: [saxs-fit-review](skills/experimental-biophysics/scattering/saxs-fit-review/SKILL.md)
- Refine existing ensemble weights after forward-model pairing: [experimental-ensemble-backcalculation](skills/experimental-biophysics/ensembles/experimental-ensemble-backcalculation/SKILL.md), [bayesian-ensemble-refinement](skills/molecular-dynamics/05-interpret-results/bayesian-ensemble-refinement/SKILL.md)

**Evidence to retain:** Observation/sample/frame identity, units, uncertainties, forward model and prior; Fit versus validation roles, paired arrays and model/weight diagnostics.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#fit-observables-or-refine-ensemble)


<a id="predict-or-review-structure"></a>
## Choose and review a structure-prediction task

A structure request needs task selection, input identity and sample-matched confidence review.

**Scientific choices:** [structure-generation-task-intake](skills/structure-prediction/intake/structure-generation-task-intake/SKILL.md), [alphafold3-input-review](skills/structure-prediction/inputs/alphafold3-input-review/SKILL.md), [alphafold3-prediction-workflow](skills/structure-prediction/predictors/alphafold3-prediction-workflow/SKILL.md), [structure-confidence-pairing](skills/structure-prediction/confidence/structure-confidence-pairing/SKILL.md)

- Identify the requested object and generation stage first: [structure-generation-task-intake](skills/structure-prediction/intake/structure-generation-task-intake/SKILL.md)
- AlphaFold3 is the selected compatible predictor: [alphafold3-input-review](skills/structure-prediction/inputs/alphafold3-input-review/SKILL.md), [alphafold3-prediction-workflow](skills/structure-prediction/predictors/alphafold3-prediction-workflow/SKILL.md)
- Review existing predicted samples: [structure-confidence-pairing](skills/structure-prediction/confidence/structure-confidence-pairing/SKILL.md)

**Evidence to retain:** Sequence/composition/chemistry and requested output; Compatible source/checkpoint/input assets and same-sample coordinate/confidence pairing.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#predict-or-review-structure)


<a id="design-backbone-and-sequence"></a>
## Carry a protein design through its identity handoffs

A new backbone or sequence is requested with fixed motifs/scaffold/context.

**Scientific choices:** [backbone-sequence-design-handoff](skills/protein-design/sequence-design/backbone-sequence-design-handoff/SKILL.md), [rfdiffusion-backbone-design](skills/protein-design/diffusion-and-generation/rfdiffusion-backbone-design/SKILL.md), [ligandmpnn-sequence-design](skills/protein-design/sequence-design/ligandmpnn-sequence-design/SKILL.md), [backbone-sequence-constraint-validation](skills/protein-design/sequence-design/backbone-sequence-constraint-validation/SKILL.md)

- Generate a backbone when required by the task: [rfdiffusion-backbone-design](skills/protein-design/diffusion-and-generation/rfdiffusion-backbone-design/SKILL.md)
- Choose LigandMPNN only for its compatible context/model branch: [ligandmpnn-sequence-design](skills/protein-design/sequence-design/ligandmpnn-sequence-design/SKILL.md)
- Validate retained identities and constraints: [backbone-sequence-design-handoff](skills/protein-design/sequence-design/backbone-sequence-design-handoff/SKILL.md), [backbone-sequence-constraint-validation](skills/protein-design/sequence-design/backbone-sequence-constraint-validation/SKILL.md)

**Evidence to retain:** Fixed-site/motif, residue/atom and chemical-context mappings; Backbone/sequence identities, stage selection and independent validation requirements.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#design-backbone-and-sequence)


<a id="review-docking-artifacts"></a>
## Prepare or review docking evidence

The question concerns a supplied receptor/ligand pose, docking result or screening comparison.

**Scientific choices:** [docking-evidence-review](skills/docking-and-screening/intake/docking-evidence-review/SKILL.md), [vina-receptor-intake](skills/docking-and-screening/preparation/vina-receptor-intake/SKILL.md), [small-molecule-pose-qa](skills/docking-and-screening/pose-validation/small-molecule-pose-qa/SKILL.md), [virtual-screening-benchmark](skills/docking-and-screening/screening/virtual-screening-benchmark/SKILL.md)

- Receptor intake for a compatible Vina task: [vina-receptor-intake](skills/docking-and-screening/preparation/vina-receptor-intake/SKILL.md)
- Existing pose identity/frame review: [small-molecule-pose-qa](skills/docking-and-screening/pose-validation/small-molecule-pose-qa/SKILL.md)
- A labeled screening comparison is actually requested: [virtual-screening-benchmark](skills/docking-and-screening/screening/virtual-screening-benchmark/SKILL.md)

**Evidence to retain:** Chemical graph/stereochemistry, receptor state, atom map and coordinate frame; Raw/processed stage and rank identity, comparison labels and failure denominator.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#review-docking-artifacts)


<a id="review-antibody-workflow"></a>
## Map antibody domains and review structural evidence

Antibody/nanobody sequences, numbering and structures require domain/chain mapping.

**Scientific choices:** [antibody-numbering-domain-mapping](skills/protein-design/antibodies/antibody-numbering-domain-mapping/SKILL.md), [antibody-structure-uncertainty-review](skills/protein-design/antibodies/antibody-structure-uncertainty-review/SKILL.md), [antibody-antigen-interface-audit](skills/protein-design/antibodies/antibody-antigen-interface-audit/SKILL.md)

- Resolve numbering/domain and query boundaries: [antibody-numbering-domain-mapping](skills/protein-design/antibodies/antibody-numbering-domain-mapping/SKILL.md)
- Inspect structure uncertainty or a claimed interface: [antibody-structure-uncertainty-review](skills/protein-design/antibodies/antibody-structure-uncertainty-review/SKILL.md), [antibody-antigen-interface-audit](skills/protein-design/antibodies/antibody-antigen-interface-audit/SKILL.md)

**Evidence to retain:** Original sequence, domain/chain pairing and numbering scheme; Observed residue maps, selected structural artifacts and qualified checks.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#review-antibody-workflow)


<a id="extract-protein-model-features"></a>
## Select and audit protein-model representations

Embeddings or residue features are requested from a compatible cached protein model.

**Scientific choices:** [protein-model-selection](skills/protein-language-models/foundations/protein-model-selection/SKILL.md), [plm-representation-contracts](skills/protein-language-models/representations/plm-representation-contracts/SKILL.md), [residue-embedding-handoff](skills/protein-language-models/representations/residue-embedding-handoff/SKILL.md)

- Choose model/objective and output representation: [protein-model-selection](skills/protein-language-models/foundations/protein-model-selection/SKILL.md), [plm-representation-contracts](skills/protein-language-models/representations/plm-representation-contracts/SKILL.md)
- Hand residue features to another task: [residue-embedding-handoff](skills/protein-language-models/representations/residue-embedding-handoff/SKILL.md)

**Evidence to retain:** Checkpoint/tokenizer/code/input/layer/pooling identity; Special-token/residue maps, saved arrays and independent output readback.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#extract-protein-model-features)


<a id="adapt-or-resume-protein-model"></a>
## Adapt or check continuation of a protein model

The request concerns a task head/adapter, protected evaluation roles or continuation state.

**Scientific choices:** [plm-adaptation-design](skills/protein-language-models/training/plm-adaptation-design/SKILL.md), [protein-benchmark-split-audit](skills/protein-language-models/evaluation/protein-benchmark-split-audit/SKILL.md), [native-plm-training-resume](skills/protein-language-models/training/native-plm-training-resume/SKILL.md), [plm-task-head-checkpoint-resume](skills/protein-language-models/training/plm-task-head-checkpoint-resume/SKILL.md)

- Specify adaptation and evaluation roles before fitting: [plm-adaptation-design](skills/protein-language-models/training/plm-adaptation-design/SKILL.md), [protein-benchmark-split-audit](skills/protein-language-models/evaluation/protein-benchmark-split-audit/SKILL.md)
- Check a matched continuation boundary: [native-plm-training-resume](skills/protein-language-models/training/native-plm-training-resume/SKILL.md), [plm-task-head-checkpoint-resume](skills/protein-language-models/training/plm-task-head-checkpoint-resume/SKILL.md)

**Evidence to retain:** Task/label/split definition and ordered input identities; Model/optimizer/scheduler/scaler/RNG state, boundary steps and matched comparison outputs.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#adapt-or-resume-protein-model)


<a id="curate-or-model-enzyme-kinetics"></a>
## Curate kinetic evidence or review enzyme prediction

Enzyme measurements, progress curves or learned kinetic predictors need a matched endpoint/construct contract.

**Scientific choices:** [curate-enzyme-kinetic-parameters](skills/scientific-evidence/enzyme-data/curate-enzyme-kinetic-parameters/SKILL.md), [enzyme-kinetics-review](skills/experimental-biophysics/kinetics/enzyme-kinetics-review/SKILL.md), [kinetic-parameter-inference-identifiability](skills/experimental-biophysics/kinetics/kinetic-parameter-inference-identifiability/SKILL.md), [enzyme-substrate-prediction-benchmark](skills/protein-language-models/evaluation/enzyme-substrate-prediction-benchmark/SKILL.md)

- Measurement/rate-model review: [curate-enzyme-kinetic-parameters](skills/scientific-evidence/enzyme-data/curate-enzyme-kinetic-parameters/SKILL.md), [enzyme-kinetics-review](skills/experimental-biophysics/kinetics/enzyme-kinetics-review/SKILL.md), [kinetic-parameter-inference-identifiability](skills/experimental-biophysics/kinetics/kinetic-parameter-inference-identifiability/SKILL.md)
- A learned parameter predictor is requested: [enzyme-substrate-prediction-benchmark](skills/protein-language-models/evaluation/enzyme-substrate-prediction-benchmark/SKILL.md)

**Evidence to retain:** Assayed and predictor-input constructs, substrate, endpoint, units and conditions; Raw observations/fit or prediction identity, identifiability limits and evaluation roles.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#curate-or-model-enzyme-kinetics)


<a id="bulk-rnaseq-handoff"></a>
## Carry bulk RNA-seq from input audit to a declared comparison

Bulk read/count/quantification inputs must be connected to a defensible design and selected downstream fit.

**Scientific choices:** [bulk-rnaseq-identity-model-intake](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-identity-model-intake/SKILL.md), [bulk-rnaseq-reference-compatibility](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-reference-compatibility/SKILL.md), [bulk-rnaseq-transcript-aware-import](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-transcript-aware-import/SKILL.md), [bulk-rnaseq-differential-expression](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-differential-expression/SKILL.md)

- Starting from reads/reference preparation: [bulk-rnaseq-reference-compatibility](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-reference-compatibility/SKILL.md)
- Starting from compatible transcript quantifications: [bulk-rnaseq-transcript-aware-import](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-transcript-aware-import/SKILL.md)
- Starting from an eligible count/design handoff: [bulk-rnaseq-identity-model-intake](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-identity-model-intake/SKILL.md), [bulk-rnaseq-differential-expression](skills/transcriptomics/bulk-rna-seq/bulk-rnaseq-differential-expression/SKILL.md)

**Evidence to retain:** Sample/library/reference and feature identities; count/abundance/offset representation; Frozen design/contrast, native output identities, missingness and actual checks.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#bulk-rnaseq-handoff)


<a id="single-cell-input-and-representation"></a>
## Audit single-cell counts, correction and representations

Single-cell inputs need capture/feature/donor identity and a representation appropriate to the next question.

**Scientific choices:** [single-cell-intake-provenance](skills/transcriptomics/single-cell/single-cell-intake-provenance/SKILL.md), [single-cell-cell-calling-qc](skills/transcriptomics/single-cell/single-cell-cell-calling-qc/SKILL.md), [single-cell-soupx-ambient-correction](skills/transcriptomics/single-cell/single-cell-soupx-ambient-correction/SKILL.md), [single-cell-normalization-clustering](skills/transcriptomics/single-cell/single-cell-normalization-clustering/SKILL.md), [single-cell-real-batch-integration](skills/transcriptomics/single-cell/single-cell-real-batch-integration/SKILL.md)

- QC and representation without optional correction: [single-cell-intake-provenance](skills/transcriptomics/single-cell/single-cell-intake-provenance/SKILL.md), [single-cell-cell-calling-qc](skills/transcriptomics/single-cell/single-cell-cell-calling-qc/SKILL.md), [single-cell-normalization-clustering](skills/transcriptomics/single-cell/single-cell-normalization-clustering/SKILL.md)
- Ambient correction is justified and suitable raw droplets exist: [single-cell-soupx-ambient-correction](skills/transcriptomics/single-cell/single-cell-soupx-ambient-correction/SKILL.md)
- Batch integration is justified: [single-cell-real-batch-integration](skills/transcriptomics/single-cell/single-cell-real-batch-integration/SKILL.md)

**Evidence to retain:** Capture/sample/donor/barcode/feature keys and original count matrix; Preserved raw/corrected/normalized objects, exclusion flags, source-row maps and correction assumptions.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#single-cell-input-and-representation)


<a id="single-cell-replicate-comparison"></a>
## Choose a donor-aware single-cell comparison

The question is within-cell-type expression or graph-neighborhood abundance across independent samples.

**Scientific choices:** [single-cell-pseudobulk-construction](skills/transcriptomics/single-cell/single-cell-pseudobulk-construction/SKILL.md), [single-cell-differential-state](skills/transcriptomics/single-cell/single-cell-differential-state/SKILL.md), [single-cell-milo-neighborhood-abundance](skills/transcriptomics/single-cell/single-cell-milo-neighborhood-abundance/SKILL.md)

- Within-cell-type expression comparison: [single-cell-pseudobulk-construction](skills/transcriptomics/single-cell/single-cell-pseudobulk-construction/SKILL.md), [single-cell-differential-state](skills/transcriptomics/single-cell/single-cell-differential-state/SKILL.md)
- Graph-neighborhood abundance comparison: [single-cell-milo-neighborhood-abundance](skills/transcriptomics/single-cell/single-cell-milo-neighborhood-abundance/SKILL.md)

**Evidence to retain:** Independent sample/donor identities, design/contrast and count representation; Keyed aggregate/neighborhood matrices, actual exposure definitions and fit/diagnostic identities.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#single-cell-replicate-comparison)


<a id="rna-format-structure-or-embedding"></a>
## Choose RNA format, secondary-structure or embedding work

The task concerns supplied RNA representations, a thermodynamic ensemble or RNA-FM features.

**Scientific choices:** [rna-omics-file-interoperability](skills/rna-computation/formats-and-mapping/rna-omics-file-interoperability/SKILL.md), [rna-structural-format-curation](skills/rna-computation/formats-and-mapping/rna-structural-format-curation/SKILL.md), [rna-secondary-structure-ensemble-computation](skills/rna-computation/secondary-structure/rna-secondary-structure-ensemble-computation/SKILL.md), [rnafm-sequence-embeddings](skills/rna-computation/language-models/rnafm-sequence-embeddings/SKILL.md)

- Inspect supplied formats and biological identity: [rna-omics-file-interoperability](skills/rna-computation/formats-and-mapping/rna-omics-file-interoperability/SKILL.md), [rna-structural-format-curation](skills/rna-computation/formats-and-mapping/rna-structural-format-curation/SKILL.md)
- Compute a selected thermodynamic ensemble: [rna-secondary-structure-ensemble-computation](skills/rna-computation/secondary-structure/rna-secondary-structure-ensemble-computation/SKILL.md)
- Export RNA-FM features: [rnafm-sequence-embeddings](skills/rna-computation/language-models/rnafm-sequence-embeddings/SKILL.md)

**Evidence to retain:** Sequence/polymer/format/axis identity and selected model/parameter settings; Native arrays with units/indexing, saved-object readback and represented residue map.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#rna-format-structure-or-embedding)


<a id="review-assays-and-lead-evidence"></a>
## Assemble assay and ADMET evidence for a research decision

Compound-level observations need comparable endpoints, identities and transparent missingness.

**Scientific choices:** [bioactivity-record-curation](skills/drug-discovery/assays/bioactivity-record-curation/SKILL.md), [concentration-response-fit](skills/drug-discovery/assays/concentration-response-fit/SKILL.md), [selectivity-panel-review](skills/drug-discovery/assays/selectivity-panel-review/SKILL.md), [metabolism-and-safety-triage](skills/drug-discovery/admet-and-pk/metabolism-and-safety-triage/SKILL.md), [lead-series-prioritization](skills/drug-discovery/lead-optimization/lead-series-prioritization/SKILL.md)

- Potency/selectivity evidence is supplied: [bioactivity-record-curation](skills/drug-discovery/assays/bioactivity-record-curation/SKILL.md), [concentration-response-fit](skills/drug-discovery/assays/concentration-response-fit/SKILL.md), [selectivity-panel-review](skills/drug-discovery/assays/selectivity-panel-review/SKILL.md)
- Metabolism/safety endpoints are supplied: [metabolism-and-safety-triage](skills/drug-discovery/admet-and-pk/metabolism-and-safety-triage/SKILL.md)
- A lead-series comparison is requested after context checks: [lead-series-prioritization](skills/drug-discovery/lead-optimization/lead-series-prioritization/SKILL.md)

**Evidence to retain:** Chemical-state/sample identity, assay conditions, endpoint/relation/value/unit and lineage; Long-form observations, conflict/missingness tables and supported comparison criteria.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#review-assays-and-lead-evidence)


<a id="review-target-engagement-or-proximity"></a>
## Review target engagement and induced proximity

Thermal/chemoproteomic measurements or ternary/degradation artifacts need endpoint-specific interpretation.

**Scientific choices:** [thermal-proteome-target-engagement](skills/experimental-biophysics/target-engagement/thermal-proteome-target-engagement/SKILL.md), [competitive-chemoproteomics-analysis](skills/experimental-biophysics/target-engagement/competitive-chemoproteomics-analysis/SKILL.md), [induced-proximity-evidence-review](skills/drug-discovery/induced-proximity/induced-proximity-evidence-review/SKILL.md)

- Thermal or chemoproteomic analysis requested: [thermal-proteome-target-engagement](skills/experimental-biophysics/target-engagement/thermal-proteome-target-engagement/SKILL.md), [competitive-chemoproteomics-analysis](skills/experimental-biophysics/target-engagement/competitive-chemoproteomics-analysis/SKILL.md)
- Ternary model/binding/degradation evidence supplied: [induced-proximity-evidence-review](skills/drug-discovery/induced-proximity/induced-proximity-evidence-review/SKILL.md)

**Evidence to retain:** Construct/partner/compound and sample/channel identity; Raw-versus-fitted/modeled evidence, source/version, dose/time and control provenance.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#review-target-engagement-or-proximity)


<a id="collect-bounded-source-records"></a>
## Collect a bounded set of scientific source records

Missing documentation or a few public records are explicitly requested before evidence curation.

**Scientific choices:** [database-evidence-integration](skills/scientific-evidence/database-integration/database-evidence-integration/SKILL.md), [compound-identity-crosswalk](skills/scientific-evidence/drug-evidence/compound-identity-crosswalk/SKILL.md), [disease-variant-assertion-curation](skills/scientific-evidence/variants-and-disease/disease-variant-assertion-curation/SKILL.md)

- Chemical identifiers/records are the requested subject: [compound-identity-crosswalk](skills/scientific-evidence/drug-evidence/compound-identity-crosswalk/SKILL.md)
- Condition-specific disease/variant assertions are requested: [disease-variant-assertion-curation](skills/scientific-evidence/variants-and-disease/disease-variant-assertion-curation/SKILL.md)
- Existing database evidence needs reconciliation: [database-evidence-integration](skills/scientific-evidence/database-integration/database-evidence-integration/SKILL.md)

**Evidence to retain:** Declared source/query/page/byte/rate budget and actual release/retrieval dates; Source rights, exact record/passage identities, raw/normalized fields and failed/blocked receipts.

[Execution and optional Palmetto handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md#collect-bounded-source-records)
