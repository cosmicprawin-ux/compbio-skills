---
name: quantum-ml-potential-domain-validation
description: "Audit learned interatomic potentials using reference-label consistency, supported chemistry, independent splits and energy-force checks before molecular simulation."
---

# Review a learned interatomic potential

Distinguish interface readiness, numerical correctness, training-domain support and scientific predictive accuracy. Require exact model revision/hash, model card and training/reference method, element set, charge/spin treatment, units, energy offsets, software/interface versions and intended task. A family name or successful import is insufficient.

For hybrid use require the full atom map, learned subset, embedding, boundary caps, electrostatics, cutoff/periodicity and MM parameters. Return a domain/reference/split matrix, energy-force/partition checks and a bounded readiness decision.

## Audit references and independence

Read [the ML force-field review decisions](../../../../references/guide-1b5b7ec0b3b4d3f4.md).

- Match reference electronic method/basis and relevant convergence settings. If codes/versions/settings differ, demonstrate compatibility on shared geometries rather than silently pooling labels. Check atom order and the coordinate frame for forces; some reference programs reorient geometries.
- Choose holdouts for the claim. Adjacent MD frames can be nearly identical across a random split. A time-separated holdout tests a different question from an independent-molecule/chemical-family holdout; protect the final test set from hyperparameter selection. Deduplication and correlation control are needed even when rows have different IDs.
- Match evaluation coverage to production chemistry, temperatures/configurations and rare transitions when claimed. Average MAE/RMSE can hide sparse, high-energy or out-of-domain failures. The review's illustrative temperature-buffer values are not universal sampling settings.
- A small held-out error, ensemble agreement or plausible short trajectory is not a calibrated guarantee outside the sampled domain. Questionable production geometries require appropriate independent references or a narrowed claim; do not relabel missing domain evidence as success.

## Preserve numerical and hybrid checks

Use tiny supported systems to compare forces with minus the energy gradient over a documented finite-difference step-size plateau. Match force sign and energy/length units, atom order and energy-offset conventions. Check energy invariance under rigid translations/rotations and identical-atom permutations, with corresponding equivariance/permutation of force vectors. Test cutoff/periodic behavior where applicable.

Conservative forces alone do not prove timestep-converged or thermostatted-ensemble correctness.

Write the actual hybrid Hamiltonian and removed/retained terms. A subtractive conceptual form is MM(all)+ML(subset)−MM(subset); it is not a universal specification of every interface. Cross interactions, capping, charge redistribution and force projection require the version-matched implementation contract. An isolated-molecule model does not automatically learn environmental response.

Inspect independent target-domain energy differences, conformer ordering, forces, outliers and any claimed strained/reactive states. Assess integration stability, timestep/precision effects and ensemble sensitivity only after the applicable native checks. A potential-energy surface is not an experimentally validated binding free-energy model.

Stop a readiness claim for unsupported chemistry or unverified units/reference/partition/domain. Keep documentary review, controlled arithmetic and native/independent quantum evidence separate. The earlier harmonic finite-difference/subtractive controls do not validate MACE, ANI, NequIP, OpenMM-ML or production MD.

Historical implementation notes and controls remain in the provenance links. No weights, inference or new dynamics are needed merely for documentary review.

## Portable execution

Use the separately staged [observable-fit-review-execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/scientific-workflows/scientific-analysis/observable-fit-review-execution/SKILL.md) for supplied fit artifacts or [peptide-method-execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/peptide-method-execution/SKILL.md) for QM/learned-potential evidence.

These execution skills do not establish the scientific assumptions above.

## Hybrid boundary detail retained from the original workflow

Audit every crossing bond, link-atom count/placement, cap identity, charge redistribution and force projection. The documented OpenMM-ML mechanical implementation has version-specific link-atom restrictions and returnInfo mapping; check that exact interface. Do not treat the conceptual subtractive expression as the full interface contract or infer environmental response from an isolated-molecule model.

## Simulation usability and deployment-domain decisions

Pair held-out force/energy errors with simulation stability and observables matched to the use case, such as structural distributions, diffusivity or free-energy surfaces. Predeclare and retain the stable-window rule, failure time and excluded unstable part for every attempted run.

Distinguish intended trajectory length, stable exposure and observable uncertainty; retain NVE energy-conservation diagnostics for conservative-force claims. [DA-M01](../../../../references/guide-65549d26e754b7b5.md)

For correlated AIMD data, supplement random CV with separated conditions and target-use configurations. Check that training structures, chemical states and relevant physics match the requested use, and explicitly assess needed nonlocal interactions when a local descriptor is used.

Compare new-condition reference labels and the requested property where reliable references exist; inventory long-range/charge/spin/phase assumptions before a readiness claim. [DA-M02](../../../../references/guide-65549d26e754b7b5.md)

## Practical result and retained limits

Return a domain/reference/split matrix, available force and hybrid-partition checks, simulation stability/observable evidence and unmet requirements. Use interface-specific link-atom and returnInfo mapping requirements rather than treating a subtractive formula as the whole hybrid contract. Documentary review and permitted arithmetic/export remain useful with explicit limits while simulation readiness is unsupported.

The selected PDF/XML passages support these bounded decisions; no learned potential, quantum calculation or dynamics is requalified.

## Release-sensitive applicability review (2026-11-29)

For a FAIRChem/UMA workflow, bind the exact checkpoint/model_id, task name, library revision and reference electronic-structure level. The pre-cutoff October 2026 changelog says current loaders reject UMA 1.0 checkpoints and identifies fairchem-core<=2.21.0 as the historical compatibility branch; retain that branch separately rather than upgrading a shared environment or relabeling old weights as current.

The newer omol D4rev fine-tune and omat r2SCAN fine-tune have different reference levels/tasks: never mix their energies or forces solely because both use UMA. Recheck charge/spin conventions, units and the applicable domain for the selected checkpoint. A maintainer recommendation or new model number is not independent evidence that it outperforms the prior model for this scientific question.

Sources: [official source 1](https://raw.githubusercontent.com/facebookresearch/fairchem/fc9c33b717e4bd9fb04d5fca149fd6beca10728f/docs/core/uma_changelog.md)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/quantum-ml-potential-domain-validation.md)
