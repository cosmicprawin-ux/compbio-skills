# CompBio Skills

**Scientific skills for computational biology, biophysics, and bioinformatics.**

Practical guidance for molecular dynamics, protein modeling, structural biology, drug discovery, and RNA-seq. Each skill explains when a method applies, the inputs it needs, and how to assess the result. Read the guides directly or use them with a research agent.

[Scientific Coverage](#scientific-coverage) · [Quickstart](#quickstart) · [Skill Example](#a-skill-in-practice) · [Workflow Maps](WORKFLOWS.md) · [Documentation](docs/README.md)

## Scientific Coverage

🧬 **Explore the scientific scope.** Select a branch for its full set of methods and tasks.

| Branch | Skills | Representative tasks |
| --- | ---: | --- |
| **[Molecular Dynamics](TREE.md#molecular-dynamics-74)** | 74 | System preparation, restart checks, trajectory analysis, free energy, and kinetic analysis |
| **[Protein Language Models](TREE.md#protein-language-models-47)** | 47 | Model selection, embeddings and pooling, variant scoring, checkpoint review, and downstream evaluation |
| **[Sequence Bioinformatics](TREE.md#sequence-bioinformatics-12)** | 12 | FASTA curation, homology and domain searches, orthology, and residue-to-reference mapping |
| **[Structural Biology](TREE.md#structural-biology-19)** | 19 | PDB/mmCIF curation, assemblies, structural alignment, and crystallography and cryo-EM validation |
| **[Structure Prediction](TREE.md#structure-prediction-24)** | 24 | AlphaFold, Boltz, and other prediction workflows, input and template provenance, and confidence review |
| **[Protein Design](TREE.md#protein-design-16)** | 16 | Backbone-to-sequence handoffs, sequence constraints, antibody domain mapping, and structure review |
| **[Experimental Biophysics](TREE.md#experimental-biophysics-20)** | 20 | ITC and SPR/BLI binding, enzyme kinetics, SAXS, FRET, NMR, and mass-spectrometry evidence |
| **[Small Molecules](TREE.md#small-molecules-15)** | 15 | Chemical identity, protonation and tautomers, conformer checks, and force-field parameter provenance |
| **[Docking and Screening](TREE.md#docking-and-screening-11)** | 11 | Receptor and ligand preparation, pose and frame checks, and screening benchmark design |
| **[Drug Discovery](TREE.md#drug-discovery-26)** | 26 | Assay interpretation, affinity and selectivity, ADME and pharmacokinetics, and target-engagement evidence |
| **[RNA Computation](TREE.md#rna-computation-6)** | 6 | RNA file formats, alignment and coordinate maps, secondary structure, and embeddings |
| **[Transcriptomics](TREE.md#transcriptomics-27)** | 27 | Bulk RNA-seq QC, quantification, study design, differential expression, and donor-aware single-cell comparisons |
| **[Systems Biology](TREE.md#systems-biology-3)** | 3 | Pathway and transcription-factor activity and versioned interaction or complex networks |
| **[Scientific Computing](TREE.md#scientific-computing-10)** | 10 | Array and table contracts, fit identifiability, uncertainty calibration, and numerical audits |
| **[Visualization](TREE.md#visualization-6)** | 6 | Reproducible structure and trajectory figures, headless rendering, and electrostatic grid checks |
| **[Scientific Evidence](TREE.md#scientific-evidence-37)** | 37 | Source lookup, citation relevance, database provenance, and linking claims to experimental records |

## Which Repository Do I Need?

- **[CompBio Skills](TREE.md):** find scientific methods, review assumptions, and check analyses.
- **[CompBio Agent](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/README.md):** discuss a project, inspect files, and follow execution or Palmetto procedures.

## Quickstart

🚀 **Start with your question and the inputs you have.**

1. **Choose a method.** Browse the [skill catalog](TREE.md) or select a [workflow](WORKFLOWS.md).
2. **Check its fit.** Read the skill's assumptions, required inputs, and relevant references.
3. **Apply and assess.** Follow the procedure and check the result against its acceptance criteria.

**Common starting points**

- [MD Restart and Continuation](WORKFLOWS.md#md-stage-or-restart) — check whether a run resumed from the intended checkpoint.
- [Free-Energy Evidence Audit](WORKFLOWS.md#audit-free-energy-data) — review MBAR sampling overlap and uncertainty.
- [Structure Prediction and Review](WORKFLOWS.md#predict-or-review-structure) — interpret confidence values and chain mapping.
- [Bulk RNA-seq Handoff](WORKFLOWS.md#bulk-rnaseq-handoff) — connect counts and sample metadata to a declared comparison.

### Molecular Dynamics by Task

- **[Prepare a System](MD_TASK_INDEX.md#prepare-a-system):** identity, force fields, topology, solvent, and membranes.
- **[Run or Resume a Simulation](MD_TASK_INDEX.md#run-or-resume-a-simulation):** engine inputs, checkpoints, and continuation.
- **[Analyze Trajectories](MD_TASK_INDEX.md#analyze-trajectories):** alignment, contacts, observables, and residue networks.
- **[Estimate Thermodynamics or Kinetics](MD_TASK_INDEX.md#estimate-thermodynamics-or-kinetics):** free energy, reweighting, and kinetic models.
- **[Interpret Results](MD_TASK_INDEX.md#interpret-results):** ensembles, allostery, and experimental comparisons.
- **[Validate and Compare](MD_TASK_INDEX.md#validate-and-compare):** replicates, stationarity, and uncertainty.

## A Skill in Practice

🧪 The **[GROMACS continuation skill](skills/molecular-dynamics/02-run-or-resume/gromacs-continuation/SKILL.md)** helps assess whether a simulation can resume from the intended checkpoint.

| Element | Example |
| --- | --- |
| Task | Resume a GROMACS run or extend its duration. |
| Inputs | Producing `.tpr`, checkpoint `.cpt`, original outputs, and target time. |
| Steps | Match the checkpoint to its run; choose appended outputs or a separate part. |
| Checks | Verify starting and final steps and times, plus continuity when appending. |
| Sources | [GROMACS 2025.1 documentation](citations/by-skill/gromacs-continuation.md). |

Read the full skill for missing checkpoints, conflicting files, and changes that require a new setup. The [MD restart workflow](WORKFLOWS.md#md-stage-or-restart) connects related methods.

## How the Skills Were Built

1. **Collect source material.** Start with primary papers, books, versioned manuals and software documentation. Review selected archived local and Palmetto runs for real inputs, logs, artifacts, and failure modes.
2. **Write reusable procedures.** Turn the evidence into a small task-specific skill with input assumptions, decision points, expected evidence, and interpretation limits. OpenAI Codex’s skill-creator informed the original package layout. Skill Seekers and book-to-skill helped extract selected documentation.
3. **Review the science and the procedure.** Review by method family and check equations, units, APIs and software versions. Anthropic’s skill-creator, Superpowers, and K-Dense guidance informed revisions, counterexamples, and validation. Independent reviewers checked selected procedures against practical examples.
4. **Index and link the evidence.** Keep skill IDs stable, link the original sources, and check the catalog and workflow links. File checks help consumers detect changed instructions.

See [validation](VALIDATION.md) for the checks readers can reproduce and [qualification](QUALIFICATION.md) for the evidence each skill supplies.

📚 [Authoring tools and source-review process](AUTHORING.md) · [Workflow verification examples](docs/WORKFLOW_EVIDENCE.md) · [Per-skill citations](citations/README.md)

## Learning and Execution

- 🎓 **Learn by doing.** The [learning paths](docs/LEARNING_PATHS.md) connect scientific methods to practice tasks and evidence checks.
- ⚙️ **Continue into execution.** [CompBio Agent](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/README.md) provides the conversational assistant, execution procedures, and Clemson Palmetto extension. Its [workflow maps](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/WORKFLOWS.md) connect those procedures to the methods here.

## Explore, Integrate, and Cite

- **Browse:** [Scientific Catalog](TREE.md) and [Workflow Maps](WORKFLOWS.md).
- **Use:** [Usage Guide](USAGE.md) and [Documentation](docs/README.md).
- **Check sources:** [Per-Skill Citations](citations/README.md) and [Bibliography](BIBLIOGRAPHY.md).
- **Integrate:** [Catalog and Verification Contract](CONSUMPTION-BOUNDARY.md).

CompBio Agent reads a checkout of this library. Other consumers can use individual skill files or the structured catalog described in the contract above.

Check the library from its repository root with Python 3.10 or later:

```console
python3 scripts/validate_library.py
```

Cite the [library](CITATION.cff) and the applicable [original sources](BIBLIOGRAPHY.md) when reporting work.

## Repository Layout

```text
skills/       Scientific skills grouped by subject and task
citations/    Bibliographic records and source-review locators
references/   Shared scientific notes
navigation/   Machine-readable indexes and workflow routes
docs/         Usage, learning paths, and library guides
scripts/      Library validation
catalog.json  Stable skill IDs, relative paths, and file digests
```

Browse the [skills folder](skills/README.md) or see the [library map](docs/LIBRARY_MAP.md) for details.

## Contributing

See the [contribution guide](CONTRIBUTING.md) for proposing a skill, correcting a source citation, or revising a procedure.

## License

Original CompBio Skills materials are licensed under the [MIT License](LICENSE). External sources retain their own terms. See [attribution](ATTRIBUTION.md) and [third-party notices](THIRD_PARTY_NOTICES.md) for source credits and license scope.
