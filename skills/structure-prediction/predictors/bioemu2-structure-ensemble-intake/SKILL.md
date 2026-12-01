---
name: bioemu2-structure-ensemble-intake
description: "Plan BioEmu2 structure, ensemble or time-lagged generation using its distinct chemical input schema, checkpoint and hardware requirements."
---

# BioEmu2 modes and input intake

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

Release-specific chemical composition/input objects, model/checkpoint and selected folded-structure, equilibrium-sampling or propagation mode; optional context/contact conditioning.

1. Choose the mode and its intended observable before selecting a checkpoint or interpreting sample order.
2. Validate chemical component/chain identities, supported conditions and time-step conventions for propagation tasks.
3. Check the pinned Linux/Python/CUDA and compute-capability matrix and any context-parallel GPU requirements in a separate runtime plan. The pinned README requires Linux with an NVIDIA GPU and at least four GPUs for context parallelism. Its documented device tests are broader than the model card's narrower smallest-tested-device statement. A CPU fallback in the checkpoint-loading API does not establish a tested end-to-end CPU workflow. Bind hardware conclusions to the exact document revision and mode.
4. Preserve output units, ensemble/trajectory semantics and exact generation settings; validate the artifact for the selected mode.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/bioemu2-structure-ensemble-intake.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

An existing BioEmu1.4.1 environment or BioEmu1 output cannot validate BioEmu2. Bind the actual selected release, model assets, propagation contract and requested output; this instruction package supplies no runtime or samples.

## Additional decision checks

- For ensemble qc, clustering and sample semantics, read [public source metadata](../../../../citations/by-skill/bioemu2-structure-ensemble-intake.md). Bind ensemble members to model/mode, conditioning, cache and sample identities.

These checks preserve the original native/evidence scope.

## Pinned release source

These release-specific decisions do not establish an installed or tested runtime.

## Practical contract and result

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/bioemu2-structure-ensemble-intake.md) records changes and actual inspected sources; the public citation page supplies source context.

## Release-sensitive decision checks

Apply the BioEmu2 model-card limits to each chosen mode: sample frequencies are not calibrated Boltzmann probabilities or quantitative free energies, and quantitative affinity prediction is outside the stated scope. Propagation is a separate generated time-lagged output, not an independently validated physical kinetic rate for a new system. Keep training dates (August–September 2026), model release (October 2026), checkpoint identity and dataset exposure distinct. Existing BioEmu 1.4.1 checks do not validate this model.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bioemu2-structure-ensemble-intake.md)
