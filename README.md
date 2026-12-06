# CompBio Skills

**Curated, verifiable scientific skills and workflows for computational biology, biophysics, and bioinformatics.**

[![Validate Library](https://github.com/cosmicprawin-ux/compbio-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/cosmicprawin-ux/compbio-skills/actions/workflows/ci.yml)
![Skills: 372](https://img.shields.io/badge/skills-372%20pinned-2ea043?style=flat-square)
![Workflows: 35](https://img.shields.io/badge/workflows-35%20routes-3776ab?style=flat-square)
![Citations: 1,008](https://img.shields.io/badge/citations-1%2C008%20sources-6e7781?style=flat-square)
![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)

CompBio Skills is an open library of structured scientific decision guides covering molecular dynamics, free-energy calculations, structure prediction, protein design, protein language models, docking, drug discovery, experimental biophysics, and RNA/transcriptomics. Read the guides directly as a researcher or load the SHA-256-pinned catalog into [CompBio Agent](https://github.com/cosmicprawin-ux/compbio-agent) or any compatible AI assistant.

[Why CompBio Skills](#why-compbio-skills) · [Skills vs. Agent](#compbio-skills-vs-compbio-agent) · [Quickstart](#quickstart) · [Scientific Coverage](#scientific-coverage) · [Skill Example](#a-skill-in-practice) · [Workflows](WORKFLOWS.md) · [Docs](docs/README.md)

---

![CompBio Skills overview](docs/assets/overview.svg)

## Why CompBio Skills?

Software manuals explain flags and syntax, but rarely consolidate scientific judgment, subtle failure modes, and acceptance checks in one place:

- **Actionable playbooks, not textbook prose:** **65 core playbooks** pair minimal runnable CLI/Python/R snippets with explicit sanity-range tables (units, thresholds, sign conventions) and **Stop / Reject** failure checks.
- **Compact & agent-ready:** Every guide follows the open `SKILL.md` layout with curated domain keywords and clean aliases, fitting comfortably inside local 16K–65K model context windows.
- **Verifiable provenance:** Schema-1 [catalog.json](catalog.json) pins all **372 skill IDs** to relative paths and SHA-256 digests, linked to [1,008 primary bibliographic records](citations/BIBLIOGRAPHY.md) and checked offline with zero third-party dependencies.

## CompBio Skills vs. CompBio Agent

The ecosystem cleanly separates portable scientific methods from agent runtime and HPC cluster operations:

| Repository | Scope | Contents |
| --- | --- | --- |
| **[CompBio Skills](TREE.md)** *(this repo)* | **Portable scientific methods & judgment** | `372` scientific skills (`skills/`), `35` workflows (`WORKFLOWS.md`), `117` shared notes (`references/`), `1,008` citations (`citations/`), pinned `catalog.json` |
| **[CompBio Agent](https://github.com/cosmicprawin-ux/compbio-agent)** | **Conversational runtime & HPC execution** | Local Gemma 4 31B + LangGraph CLI, workspace & biophysics tools, reviewed Slurm planning, general execution skills (`skills/execution/`), and optional Palmetto skills (`skills/sites/palmetto/`) |

## Quickstart

Browse the [complete skill tree](TREE.md), pick one of the **35 end-to-end workflows** in [WORKFLOWS.md](WORKFLOWS.md), or verify the catalog locally with Python 3.10+ (no external packages required):

```sh
git clone https://github.com/cosmicprawin-ux/compbio-skills.git
cd compbio-skills
python3 -B scripts/validate_library.py
```

**Popular starting routes:**

- [OpenMM, GROMACS, Amber & NAMD MD Lifecycle](WORKFLOWS.md#run-openmm-or-engine-md-lifecycle): setup, minimization, equilibration, production, and validation.
- [MD Restart & Continuation](WORKFLOWS.md#md-stage-or-restart): checkpoint verification and safe extension without silent step-0 resets.
- [Free-Energy & PLUMED Evidence Audit](WORKFLOWS.md#audit-free-energy-data): ABFE/RBFE cycles, MBAR/TI overlap, WHAM, and CV convergence.
- [Structure Curation, pKa & MolProbity QC](WORKFLOWS.md#curate-and-validate-structures): PDB/mmCIF prep, PROPKA/DelPhi pKa, and stereochemical checks.
- [Structure Prediction & Ensemble Comparison](WORKFLOWS.md#compare-structure-predictors-and-ensembles): AlphaFold 2/3, Boltz-2, Chai-1, ColabFold, BioEmu, and AFDB confidence.
- [Statistical Rigor, Curation & Failure Triage](WORKFLOWS.md#audit-statistical-rigor-curation-and-reproducibility): data leakage, dataset provenance, citation verification, and crash triage.

## Scientific Coverage

Select any branch to browse its stable skill IDs in [TREE.md](TREE.md).

| Branch | Skills | Representative Topics |
| --- | ---: | --- |
| **[Molecular Dynamics](TREE.md#molecular-dynamics-78)** | 78 | OpenMM/GROMACS/Amber/NAMD prep & restarts, membranes, PCA/contacts, ABFE/RBFE/MBAR/TI/WHAM/PLUMED, kinetics |
| **[Protein Language Models](TREE.md#protein-language-models-48)** | 48 | ESM-2/3/C, ProtT5, embeddings & pooling, zero-shot variant scoring, mutation ΔΔG antisymmetry, homology splits |
| **[Scientific Evidence](TREE.md#scientific-evidence-40)** | 40 | Citation & retraction verification, public bio-database crosswalks, AlphaGenome regulatory review, claim grounding |
| **[Transcriptomics](TREE.md#transcriptomics-28)** | 28 | Bulk RNA-seq QC & `edgeR`/`DESeq2`, Scanpy single-cell pipelines, donor-aware pseudobulk, CellGemma, spatial |
| **[Drug Discovery](TREE.md#drug-discovery-27)** | 27 | Concentration–response fits, selectivity panels, SAR/QSAR splits, TxGemma ADMET triage, PK/PBPK, target engagement |
| **[Structure Prediction](TREE.md#structure-prediction-26)** | 26 | AlphaFold 2/3, Boltz-2, Chai-1, ColabFold, BioEmu, local MMseqs2 MSAs, AFDB/AlphaMissense lookup, confidence review |
| **[Structural Biology](TREE.md#structural-biology-21)** | 21 | PDB/mmCIF curation, biological assemblies, PROPKA/DelPhi/APBS pKa & protonation, MolProbity QC, USalign |
| **[Experimental Biophysics](TREE.md#experimental-biophysics-20)** | 20 | ITC isotherms (`c`-value), SPR/BLI global kinetics, enzyme kinetics, SAXS Guinier/CorMap, FRET, NMR, structural MS |
| **[Protein Design](TREE.md#protein-design-16)** | 16 | RFdiffusion backbone & motif scaffolding, LigandMPNN/ProteinMPNN, refolding `scRMSD` handoffs, antibody numbering |
| **[Small Molecules](TREE.md#small-molecules-15)** | 15 | Chemical identity, Dimorphite-DL/RDKit protonation & tautomers, ETKDG 3D conformers, Vina PDBQT, GAFF2/RESP |
| **[Sequence Bioinformatics](TREE.md#sequence-bioinformatics-13)** | 13 | FASTA curation, MMseqs2/BLAST/HMMER homology, Foldseek 3Di structural search, orthology, domains, SIFTS mapping |
| **[Scientific Computing](TREE.md#scientific-computing-13)** | 13 | Split-conformal UQ, statistical rigor & leakage audits, dataset curation, numerical crash triage, MLIP validation |
| **[Docking and Screening](TREE.md#docking-and-screening-12)** | 12 | Vina/Meeko receptor prep, GNINA ML vs. physics rescoring, DiffDock, symmetry-corrected `spyrmsd`, VS benchmarks |
| **[RNA Computation](TREE.md#rna-computation-6)** | 6 | RNA format interoperability, coordinate maps, ViennaRNA MFE/partition ensembles, RNA-FM embeddings |
| **[Visualization](TREE.md#visualization-6)** | 6 | Reproducible headless PyMOL, ChimeraX, and VMD figure scripts, trajectory provenance, electrostatic grids |
| **[Systems Biology](TREE.md#systems-biology-3)** | 3 | Pathway and transcription-factor activity inference, versioned typed interaction and complex networks |

<details>
<summary><strong>Featured playbooks, cross-cutting rigor &amp; open-model bridges</strong></summary>

- **Biophysics & Structural Playbooks:** Full **OpenMM** lifecycle (`openmm-system-preparation`, `openmm-minimization-equilibration`, `openmm-production`, `openmm-restart`), mutation **ΔΔG** curation (`protein-mutation-ddg-curation-and-evaluation`), **PROPKA / DelPhi / APBS** pKa review (`continuum-pka-propka-delphi-review`), **MolProbity / USalign / DSSP / FreeSASA** audits (`structure-quality-molprobity-audit`), **PLUMED** CV audits (`plumed-collective-variable-audit`), and **Foldseek** 3Di search (`foldseek-structural-homology-search`).
- **Cross-Cutting Scientific Rigor:** [experimental-and-statistical-rigor-audit](skills/scientific-computing/fitting/experimental-and-statistical-rigor-audit/SKILL.md), [scientific-dataset-curation-and-provenance](skills/scientific-computing/data/scientific-dataset-curation-and-provenance/SKILL.md), [literature-and-citation-verification](skills/scientific-evidence/citations-and-memory/literature-and-citation-verification/SKILL.md), and [numerical-reproducibility-and-failure-triage](skills/scientific-computing/data/numerical-reproducibility-and-failure-triage/SKILL.md).
- **Predictive Model & Public-Database Bridges:** [alphafold3-prediction-workflow](skills/structure-prediction/predictors/alphafold3-prediction-workflow/SKILL.md), [afdb-alphamissense-api-lookup](skills/structure-prediction/confidence/afdb-alphamissense-api-lookup/SKILL.md), [alphagenome-regulatory-variant-review](skills/scientific-evidence/variants-and-disease/alphagenome-regulatory-variant-review/SKILL.md), [txgemma-therapeutic-property-triage](skills/drug-discovery/predictive-models/txgemma-therapeutic-property-triage/SKILL.md), [cellgemma-single-cell-perturbation](skills/transcriptomics/single-cell/cellgemma-single-cell-perturbation/SKILL.md), [gnina-ml-docking-vs-physics-audit](skills/docking-and-screening/ligand-docking/gnina-ml-docking-vs-physics-audit/SKILL.md), [msa-generation-mmseqs2-colabfold](skills/structure-prediction/inputs/msa-generation-mmseqs2-colabfold/SKILL.md), and [biophysics-database-api-lookup](skills/scientific-evidence/database-integration/biophysics-database-api-lookup/SKILL.md).
- **Molecular Dynamics by Task:** [Prepare](MD_TASK_INDEX.md#prepare-a-system) · [Run or Resume](MD_TASK_INDEX.md#run-or-resume-a-simulation) · [Analyze](MD_TASK_INDEX.md#analyze-trajectories) · [Thermodynamics & Kinetics](MD_TASK_INDEX.md#estimate-thermodynamics-or-kinetics) · [Interpret](MD_TASK_INDEX.md#interpret-results) · [Validate](MD_TASK_INDEX.md#validate-and-compare)

</details>

## A Skill in Practice

The **[GROMACS continuation skill](skills/molecular-dynamics/02-run-or-resume/gromacs-continuation/SKILL.md)** illustrates the layout used across the 65 core playbooks:

| Element | Example |
| --- | --- |
| Task | Resume a GROMACS run or extend its duration without silent step-0 restarts. |
| Runnable commands | `gmx check -f state.cpt`, `gmx convert-tpr -extend <ps>`, explicit `gmx mdrun -cpi state.cpt -noappend`. |
| Sanity-range table | Exact `step_start == step_cpt`, `t_end - t_start == nsteps * dt`, append checksum & offset checks. |
| Stop / Reject gates | Reject missing `-cpi`, reject physical parameter changes disguised as extensions, reject bypassing checksum errors. |
| Sources | [Per-skill citations](citations/by-skill/gromacs-continuation.md). |

## Repository Layout

```text
skills/       372 scientific skills grouped across 16 subject branches
navigation/   Machine-readable skill, workflow (35), reference, and qualification indexes
citations/    1,008 bibliographic records, BIBLIOGRAPHY.md, and per-skill source pages
references/   117 shared scientific decision notes
docs/         Authoring, validation, consumption contract, learning paths, and library map
scripts/      Zero-dependency integrity, link, privacy, and hygiene validator
catalog.json  Stable skill IDs, curated keywords, relative paths, and SHA-256 digests
```

See [docs/README.md](docs/README.md), [docs/CONSUMPTION-BOUNDARY.md](docs/CONSUMPTION-BOUNDARY.md), [docs/AUTHORING.md](docs/AUTHORING.md), and [QUALIFICATION.md](QUALIFICATION.md) for integration and methodology details.

## Contributing, Citation & License

See [CONTRIBUTING.md](CONTRIBUTING.md) to propose a skill or refine a citation, and cite [CITATION.cff](CITATION.cff) alongside the applicable [original scientific sources](citations/BIBLIOGRAPHY.md). Original materials are licensed under the [MIT License](LICENSE); external works retain their own terms (see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)).
