---
name: generative-ensemble-validation
description: "Validate BioEmu and BioEmu2 sample distributions, physical support and experiment pairing without assuming generated order is time or frequencies are calibrated."
---

Use for interpreting samples from BioEmu or BioEmu2 after generation or before downstream ensemble claims. Require exact model/version/weights identifier, sequence and construct, conditioning/context, seeds, generation/filtering settings and sample lineage. Missing generation provenance prevents a calibrated distribution claim; neither a filename nor an empty metadata dictionary establishes it.

Read the model-specific contract first. Original BioEmu and BioEmu2 differ in purpose/training and supported interpretation. In particular BioEmu2's model card says its uncalibrated sampling frequencies must not be interpreted as calibrated Boltzmann probabilities or quantitative free energies. Do not transfer equilibrium claims from BioEmu's evaluations to BioEmu2 or to an untested protein/condition.

Audit coordinates, chain/residue/atom identity, stereochemistry and missing regions, clashes and topology, training/benchmark overlap and domain applicability. Record rejected/filtered samples and how filtering changes the distribution. Cluster/measure diversity with robust structural features and independent seeds; raw count and near-duplicate structures are not independent experimental evidence.

For ensemble comparison, use experiment-matched back-calculation with held-out observables, uncertainty and prior-support checks. Contrast against appropriate experimental structures and baseline ensembles at the same observable/condition level. Distinguish conformational coverage from calibrated populations; an apparently diverse structure set can have wrong relative occupancies. Reweighting cannot add conformations absent from the prior and cannot repair unsupported forward models.

Ordinary independently generated structure or ensemble sample order is not physical time. Do not estimate transition counts, MSM lag times, barriers or slow kinetics from that ordering. BioEmu2 separately exposes lagged propagation with lag_time_ns-conditioned endpoints; preserve the declared mode, input state and lag rather than treating those endpoints as independent equilibrium draws. A model-time label does not establish calibrated physical rates for a new system: kinetic use needs validated transition/time semantics and independent kinetic evidence. Free-energy landscapes need validated probability semantics, adequate support and uncertainty; BioEmu2's uncalibrated counts do not supply them. Subsequent MD is a separate workflow requiring its own preparation and sampling/kinetic validation; short relaxation does not calibrate a generator automatically.

Return provenance and applicability, structural-quality/coverage summaries, duplication/filtering effects, observable validation and a separate list of population/thermodynamic/kinetic claims that remain unestablished. No model weights were downloaded or GPU inference run for this library; supplied controls exercise contract rejection only. This skill does not reopen any closed conformer-generation project.

Read [public source metadata](../../../../citations/by-skill/generative-ensemble-validation.md) for the exact local passages and limits.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/generative-ensemble-validation.md)
