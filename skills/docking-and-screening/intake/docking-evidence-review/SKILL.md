---
name: docking-evidence-review
description: "Review docking preparation and results while separating chemical/pose plausibility, pose ranking, screening enrichment and affinity evidence."
---

# Docking evidence review

Review the requested docking artifact using the actual chemical state, task and evaluation role.

1. Resolve whether the input is a small molecule or peptide, whether the binding site is known, and whether the user wants a plan, a pose review, or comparison. For a small molecule, check that the exact receptor state and ligand chemical graph survive preparation. Track binding-site definition, chain and assembly, retained ions or cofactors, stereochemistry, and protonation assumptions. Version-pin the engine, input format and scoring mode when repeating a run.
2. Use Vina and Meeko references for compatible small-molecule workflows. For peptides, select a method documented for peptide flexibility. Consider FlexPepDock when a starting pose supports local refinement. Evaluate AutoDock CrankPep or a documented HADDOCK workflow for the available site information and restraints. Use the tool’s current requirements for the exact peptide class and receptor model.
3. For a reference complex, define redocking or cross-docking and align the intended receptor region before comparing poses. Verify ligand identity and use symmetry-aware mapping where appropriate. Report clashes and chemically invalid geometry, and distinguish rank, pose recovery, and any measured affinity. Treat a Vina score as a value from the chosen scoring function under the recorded settings.
4. For an authorized execution request, hand off verified inputs, controls and expected outputs to the chosen execution workflow.

[Vina basic docking](https://autodock-vina.readthedocs.io/en/latest/docking_basic.html) · [Meeko ligand preparation](https://meeko.readthedocs.io/en/develop/lig_overview.html) · [PoseBusters](https://doi.org/10.1039/D3SC04185A) · [FlexPepDock](https://docs.rosettacommons.org/docs/latest/application_documentation/docking/flex-pep-dock) · [AutoDock CrankPep](https://pmc.ncbi.nlm.nih.gov/articles/PMC6954657/)

## Paper-grounded decision extension

- **SC-P2**: Separate the model-ranked candidate from an oracle selected using experimental reference RMSD. Match target task, sample budget, alignment/mask and evaluation definition before comparing scores. FoldBench rankings and LRMSD/LDDT-PLI thresholds describe its dated versions/tasks; they are not universal ligand correctness or affinity rules.
- **SC-D1**: Report chemical consistency, intramolecular plausibility, receptor/cofactor clashes and reference-pose recovery separately. Preserve an exact-state audit in addition to PoseBusters-normalized chemical checks. The paper normalizes charge/protonation and removes isotopes for one chemical comparison; its pass is not an exact-state or experimental-binding certificate.
- **SC-D2**: Name the validation configuration and thresholds; preserve raw and minimized poses and evaluate both under the same reference/frame. Use failed checks diagnostically instead of hiding them with relaxation. Paper tolerances were chosen on particular crystal benchmark sets; UFF plausibility is not a binding free-energy calculation.
- **SC-D3**: Choose which of these distinct tasks is being assessed and require matched controls/reference labels for that task. Do not infer affinity ranking from pose recovery or screening enrichment. The inspected CASP16 methods provide separate pose and affinity tasks, stage-specific information and evaluation definitions. Neither that dated benchmark nor an older citation establishes a current engine ranking, universal rejection of docking or mandatory preparation settings.

## Additional pose, affinity and perturbation evidence

- **SD-03** — Report pose recovery and affinity ranking separately; declare reference alignment/symmetry, affinity metric, experimental-error assumptions and previously disclosed target exclusions. CASP16 experimental-error values are assessment assumptions, not universal IC50 error bars or deployment guarantees.
- **SD-04** — Use chemically motivated receptor/ligand perturbation challenges to test sensitivity; retain the unmodified prediction and inspect contacts and clashes in addition to pose similarity. Adversarial mutations are computational challenges; without independent binding measurements they do not certify nonbinders or prove the models learn no physics.
- **SD-05** — Evaluate the actual input-generation regime (crystal, apo-docked, predicted-receptor docked or cofolded); compare pose selection and averaging only on matched held-out labels. The reported evidence is CASF-2016 and specific model/structure generators; it does not establish prospective nonbinder discrimination or a universal averaging rule.

[Earlier source-located decisions](../../../../references/guide-cb999d17d6d22cdd.md)

[Source-located decisions](../../../../references/guide-a609c48f9da3102c.md) · [public source metadata](../../../../citations/by-skill/docking-evidence-review.md)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/docking-evidence-review.md)
