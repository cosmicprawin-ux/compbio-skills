# Molecular dynamics skills by task

Choose among the 78 scientific MD skills by task. For general execution and optional Palmetto profiles, use the [Agent MD workflow map](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/MD_TASK_INDEX.md).

## Prepare a system

| Task | Scientific skills |
| --- | --- |
| Identify the engine and stage from existing files | [MD stage intake][md-stage-intake] |
| Build an engine-specific system | [Amber system preparation][amber-system-preparation], [GROMACS system preparation][gromacs-system-preparation], or [NAMD system preparation][namd-system-preparation], or [OpenMM system preparation][openmm-system-preparation] |
| Prepare a complete solvated complex with a ligand, cofactor, metal, or nonstandard residue | [Complete-complex parameter compatibility][complete-complex-parameter-compatibility] and [native preparation handoff][complex-preparation-native-handoff]. Add [metal-site intake][metal-site-parameterization-intake], [nonstandard residue parameters][nonstandard-residue-parameterization], or [covalent adduct topology][covalent-adduct-topology-handoff] as needed. |
| Orient a membrane protein, build its bilayer, or assess initial relaxation | [Membrane orientation][membrane-protein-orientation-intake], [bilayer construction][membrane-protein-bilayer-construction], and [membrane relaxation][membrane-relaxation-equilibration-review] for their respective stages |
| Build a coarse-grained system or check elastic network modes | [Martini preparation][martini-protein-preparation] for a mapped molecular system, or [elastic network modes][protein-elastic-network-modes] for the normal-mode task |
| Define an Amber QM/MM region | [QM/MM region preparation][amber-qmmm-region-preparation] for region, embedding, and boundary readback |

## Run or resume a simulation

| Task | Scientific skills |
| --- | --- |
| Minimize, equilibrate, or run production with Amber | [Minimization][amber-minimization], [equilibration][amber-equilibration], [production][amber-production] |
| Minimize, equilibrate, or run production with GROMACS | [Minimization][gromacs-minimization], [equilibration][gromacs-equilibration], [production][gromacs-production] |
| Minimize, equilibrate, or run production with NAMD | [Minimization][namd-minimization], [equilibration][namd-equilibration], [production][namd-production] |
| Minimize, equilibrate, or run production with OpenMM | [Minimization and equilibration][openmm-minimization-equilibration], [production][openmm-production] |
| Resume a run or add time | [MD stage intake][md-stage-intake] if the engine is unclear. Otherwise choose [Amber restart][amber-restart], [GROMACS continuation][gromacs-continuation], [NAMD restart][namd-restart], or [OpenMM restart][openmm-restart]. |
| Run or continue an enhanced sampling or pulling protocol | [Constant-force SMD][constant-force-smd], [constant-velocity SMD][constant-velocity-smd], [temperature replica exchange][temperature-replica-exchange], [well-tempered metadynamics][well-tempered-metadynamics], or [GaMD staging and restart][gamd-staging-and-restart] |

## Analyze trajectories

| Task | Scientific skills |
| --- | --- |
| Check topology, imaging, RMSD, or a sequence of trajectory segments | [Trajectory analysis][trajectory-analysis] and [segment stitching][trajectory-segment-stitching] |
| Measure contacts, hydrogen bonds, water bridges, or secondary structure | [Contact occupancy][trajectory-contact-occupancy], [hydrogen bonds and water bridges][trajectory-hydrogen-bonds-water-bridges], or [secondary structure][trajectory-secondary-structure] |
| Analyze hydration, local solvent structure, or membrane lipids | [Solvent RDF][trajectory-solvent-rdf], [hydration grids][hydration-grid-analysis], [hydration shell observables][hydration-shell-observable-review], or [membrane lipid analysis][membrane-lipid-trajectory-analysis] |
| Analyze collective motion or translational diffusion | [Trajectory PCA][trajectory-pca] or [mean-square displacement and diffusion][trajectory-msd-diffusion-review]. Add [membrane lipid analysis][membrane-lipid-trajectory-analysis] for lipid mobility. |
| Construct or compare residue networks | [Network construction][residue-network-construction] and [network comparison][allosteric-network-comparison]. For a mechanism claim, continue to [Interpret results](#interpret-results). |

## Estimate thermodynamics or kinetics

| Task | Scientific skills |
| --- | --- |
| Set up or audit an alchemical binding cycle | [Alchemical setup][alchemical-free-energy-setup], [absolute-binding restraint checks][absolute-binding-restraint-validation], or [relative-binding cycle checks][relative-binding-cycle-validation] |
| Audit BAR/MBAR, TI, solvation, or nonequilibrium work | [BAR/MBAR audit][free-energy-bar-audit], [Amber TI readback][amber-ti-output-review], [equilibrium solvation review][equilibrium-solvation-free-energy-review], or [nonequilibrium work audit][nonequilibrium-work-batch-audit] |
| Analyze a PMF or infer membrane permeability | [Umbrella overlap and reweighting][umbrella-overlap-reweighting] for umbrella windows, [well-tempered metadynamics][well-tempered-metadynamics] or [PLUMED collective-variable audit][plumed-collective-variable-audit] for bias history and convergence, or [membrane permeation PMF][membrane-permeation-pmf-interpretation] for conditional permeability |
| Estimate endpoint binding energy or review PB/GB energies | [MM/PBSA and MM/GBSA review][endpoint-mmpbsa-mmgbsa-review] for endpoint binding, or [continuum electrostatics review][continuum-electrostatics-energy-review] for partner energies and grids |
| Infer kinetics from trajectories, milestones, or weighted ensembles | [Trajectory kinetics checks][trajectory-kinetics-validation] and [Markov state model validation][markov-state-kinetic-validation] for lagged state data. Choose [milestoning][milestoning-kinetic-inference] for milestone statistics or [weighted-ensemble rates][weighted-ensemble-rate-analysis] for weighted flux and lineage. |
| Review a QM/MM reaction path, reaction free energy, or rate | [Reaction QM/MM free-energy validation][reaction-qmmm-free-energy-validation], with [QM/MM region preparation][amber-qmmm-region-preparation] when auditing the underlying Amber region |

## Interpret results

| Task | Scientific skills |
| --- | --- |
| Decide what a network change says about allostery | [Allosteric mechanism evidence][allosteric-mechanism-evidence] and [network comparison][allosteric-network-comparison]. Return to [network construction][residue-network-construction] if the graph itself needs checking. |
| Compare observables to data or refine ensemble weights | [Experimental ensemble backcalculation][experimental-ensemble-backcalculation], [SAXS fit review][saxs-fit-review] for supplied SAXS data, and [Bayesian ensemble refinement][bayesian-ensemble-refinement] for a reweighting task |
| Interpret a generated protein ensemble or compare peptide ensembles across solvents | [Generative ensemble validation][generative-ensemble-validation] or [solvent-dependent peptide ensemble validation][solvent-dependent-peptide-ensemble-validation] |
| Compare a binding free-energy estimate with experiments | [Experiment-matched free-energy benchmarking][experiment-matched-free-energy-benchmarking]. Reuse [relative-binding cycle checks][relative-binding-cycle-validation] if reviewing network estimates. |
| Find archived simulation evidence or prepare a figure from it | [MD archive discovery][md-archive-discovery], [MD protocol evidence][md-protocol-evidence], or [trajectory figure provenance][trajectory-figure-provenance] |

## Validate and compare

| Task | Scientific skills |
| --- | --- |
| Check sampling, replica uncertainty, or constant-pH state logs | [MD sampling review][md-sampling-review], [replica uncertainty][md-replica-uncertainty], or [Amber constant-pH validation][amber-constant-ph-validation] |
| Compare energies, forces, or a simulation backend | [Cross-engine static energies][cross-engine-static-energy-comparison], [force and energy gradients][force-energy-gradient-validation], and [MD backend qualification][md-backend-qualification-review] |
| Profile accelerator performance | [MD accelerator profiling][md-accelerator-profiling] for matched inputs and timing of completed work |


[absolute-binding-restraint-validation]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/absolute-binding-restraint-validation/SKILL.md
[alchemical-free-energy-setup]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/alchemical-free-energy-setup/SKILL.md
[allosteric-mechanism-evidence]: skills/molecular-dynamics/05-interpret-results/allosteric-mechanism-evidence/SKILL.md
[allosteric-network-comparison]: skills/molecular-dynamics/03-analyze-trajectories/allosteric-network-comparison/SKILL.md
[amber-constant-ph-validation]: skills/molecular-dynamics/06-validate-and-compare/amber-constant-ph-validation/SKILL.md
[amber-equilibration]: skills/molecular-dynamics/02-run-or-resume/amber-equilibration/SKILL.md
[amber-minimization]: skills/molecular-dynamics/02-run-or-resume/amber-minimization/SKILL.md
[amber-production]: skills/molecular-dynamics/02-run-or-resume/amber-production/SKILL.md
[amber-qmmm-region-preparation]: skills/molecular-dynamics/01-prepare-system/amber-qmmm-region-preparation/SKILL.md
[amber-restart]: skills/molecular-dynamics/02-run-or-resume/amber-restart/SKILL.md
[amber-system-preparation]: skills/molecular-dynamics/01-prepare-system/amber-system-preparation/SKILL.md
[amber-ti-output-review]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/amber-ti-output-review/SKILL.md
[bayesian-ensemble-refinement]: skills/molecular-dynamics/05-interpret-results/bayesian-ensemble-refinement/SKILL.md
[complete-complex-parameter-compatibility]: skills/molecular-dynamics/01-prepare-system/complete-complex-parameter-compatibility/SKILL.md
[complex-preparation-native-handoff]: skills/molecular-dynamics/01-prepare-system/complex-preparation-native-handoff/SKILL.md
[constant-force-smd]: skills/molecular-dynamics/02-run-or-resume/constant-force-smd/SKILL.md
[constant-velocity-smd]: skills/molecular-dynamics/02-run-or-resume/constant-velocity-smd/SKILL.md
[continuum-electrostatics-energy-review]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/continuum-electrostatics-energy-review/SKILL.md
[covalent-adduct-topology-handoff]: skills/molecular-dynamics/01-prepare-system/covalent-adduct-topology-handoff/SKILL.md
[cross-engine-static-energy-comparison]: skills/molecular-dynamics/06-validate-and-compare/cross-engine-static-energy-comparison/SKILL.md
[endpoint-mmpbsa-mmgbsa-review]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/endpoint-mmpbsa-mmgbsa-review/SKILL.md
[equilibrium-solvation-free-energy-review]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/equilibrium-solvation-free-energy-review/SKILL.md
[experiment-matched-free-energy-benchmarking]: skills/molecular-dynamics/05-interpret-results/experiment-matched-free-energy-benchmarking/SKILL.md
[experimental-ensemble-backcalculation]: skills/experimental-biophysics/ensembles/experimental-ensemble-backcalculation/SKILL.md
[force-energy-gradient-validation]: skills/molecular-dynamics/06-validate-and-compare/force-energy-gradient-validation/SKILL.md
[free-energy-bar-audit]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/free-energy-bar-audit/SKILL.md
[gamd-staging-and-restart]: skills/molecular-dynamics/02-run-or-resume/gamd-staging-and-restart/SKILL.md
[generative-ensemble-validation]: skills/molecular-dynamics/05-interpret-results/generative-ensemble-validation/SKILL.md
[gromacs-continuation]: skills/molecular-dynamics/02-run-or-resume/gromacs-continuation/SKILL.md
[gromacs-equilibration]: skills/molecular-dynamics/02-run-or-resume/gromacs-equilibration/SKILL.md
[gromacs-minimization]: skills/molecular-dynamics/02-run-or-resume/gromacs-minimization/SKILL.md
[gromacs-production]: skills/molecular-dynamics/02-run-or-resume/gromacs-production/SKILL.md
[gromacs-system-preparation]: skills/molecular-dynamics/01-prepare-system/gromacs-system-preparation/SKILL.md
[hydration-grid-analysis]: skills/molecular-dynamics/03-analyze-trajectories/hydration-grid-analysis/SKILL.md
[hydration-shell-observable-review]: skills/molecular-dynamics/03-analyze-trajectories/hydration-shell-observable-review/SKILL.md
[markov-state-kinetic-validation]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/markov-state-kinetic-validation/SKILL.md
[martini-protein-preparation]: skills/molecular-dynamics/01-prepare-system/martini-protein-preparation/SKILL.md
[md-accelerator-profiling]: skills/molecular-dynamics/06-validate-and-compare/md-accelerator-profiling/SKILL.md
[md-archive-discovery]: skills/scientific-evidence/simulation-and-quantum/md-archive-discovery/SKILL.md
[md-backend-qualification-review]: skills/molecular-dynamics/06-validate-and-compare/md-backend-qualification-review/SKILL.md
[md-protocol-evidence]: skills/scientific-evidence/simulation-and-quantum/md-protocol-evidence/SKILL.md
[md-replica-uncertainty]: skills/molecular-dynamics/06-validate-and-compare/md-replica-uncertainty/SKILL.md
[md-sampling-review]: skills/molecular-dynamics/06-validate-and-compare/md-sampling-review/SKILL.md
[md-stage-intake]: skills/molecular-dynamics/02-run-or-resume/md-stage-intake/SKILL.md
[membrane-lipid-trajectory-analysis]: skills/molecular-dynamics/03-analyze-trajectories/membrane-lipid-trajectory-analysis/SKILL.md
[membrane-permeation-pmf-interpretation]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/membrane-permeation-pmf-interpretation/SKILL.md
[membrane-protein-bilayer-construction]: skills/molecular-dynamics/01-prepare-system/membrane-protein-bilayer-construction/SKILL.md
[membrane-protein-orientation-intake]: skills/molecular-dynamics/01-prepare-system/membrane-protein-orientation-intake/SKILL.md
[membrane-relaxation-equilibration-review]: skills/molecular-dynamics/01-prepare-system/membrane-relaxation-equilibration-review/SKILL.md
[metal-site-parameterization-intake]: skills/molecular-dynamics/01-prepare-system/metal-site-parameterization-intake/SKILL.md
[milestoning-kinetic-inference]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/milestoning-kinetic-inference/SKILL.md
[namd-equilibration]: skills/molecular-dynamics/02-run-or-resume/namd-equilibration/SKILL.md
[namd-minimization]: skills/molecular-dynamics/02-run-or-resume/namd-minimization/SKILL.md
[namd-production]: skills/molecular-dynamics/02-run-or-resume/namd-production/SKILL.md
[namd-restart]: skills/molecular-dynamics/02-run-or-resume/namd-restart/SKILL.md
[namd-system-preparation]: skills/molecular-dynamics/01-prepare-system/namd-system-preparation/SKILL.md
[nonequilibrium-work-batch-audit]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/nonequilibrium-work-batch-audit/SKILL.md
[nonstandard-residue-parameterization]: skills/molecular-dynamics/01-prepare-system/nonstandard-residue-parameterization/SKILL.md
[openmm-restart]: skills/molecular-dynamics/02-run-or-resume/openmm-restart/SKILL.md
[protein-elastic-network-modes]: skills/molecular-dynamics/03-analyze-trajectories/protein-elastic-network-modes/SKILL.md
[reaction-qmmm-free-energy-validation]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/reaction-qmmm-free-energy-validation/SKILL.md
[relative-binding-cycle-validation]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/relative-binding-cycle-validation/SKILL.md
[residue-network-construction]: skills/molecular-dynamics/03-analyze-trajectories/residue-network-construction/SKILL.md
[saxs-fit-review]: skills/experimental-biophysics/scattering/saxs-fit-review/SKILL.md
[solvent-dependent-peptide-ensemble-validation]: skills/molecular-dynamics/05-interpret-results/solvent-dependent-peptide-ensemble-validation/SKILL.md
[temperature-replica-exchange]: skills/molecular-dynamics/02-run-or-resume/temperature-replica-exchange/SKILL.md
[trajectory-analysis]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-analysis/SKILL.md
[trajectory-contact-occupancy]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-contact-occupancy/SKILL.md
[trajectory-figure-provenance]: skills/visualization/figures/trajectory-figure-provenance/SKILL.md
[trajectory-hydrogen-bonds-water-bridges]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-hydrogen-bonds-water-bridges/SKILL.md
[trajectory-kinetics-validation]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/trajectory-kinetics-validation/SKILL.md
[trajectory-msd-diffusion-review]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-msd-diffusion-review/SKILL.md
[trajectory-pca]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-pca/SKILL.md
[trajectory-secondary-structure]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-secondary-structure/SKILL.md
[trajectory-segment-stitching]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-segment-stitching/SKILL.md
[trajectory-solvent-rdf]: skills/molecular-dynamics/03-analyze-trajectories/trajectory-solvent-rdf/SKILL.md
[umbrella-overlap-reweighting]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/umbrella-overlap-reweighting/SKILL.md
[weighted-ensemble-rate-analysis]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/weighted-ensemble-rate-analysis/SKILL.md
[well-tempered-metadynamics]: skills/molecular-dynamics/02-run-or-resume/well-tempered-metadynamics/SKILL.md
[openmm-minimization-equilibration]: skills/molecular-dynamics/02-run-or-resume/openmm-minimization-equilibration/SKILL.md
[openmm-production]: skills/molecular-dynamics/02-run-or-resume/openmm-production/SKILL.md
[openmm-system-preparation]: skills/molecular-dynamics/01-prepare-system/openmm-system-preparation/SKILL.md
[plumed-collective-variable-audit]: skills/molecular-dynamics/04-estimate-thermodynamics-or-kinetics/plumed-collective-variable-audit/SKILL.md
