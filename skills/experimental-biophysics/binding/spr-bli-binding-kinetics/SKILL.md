---
name: spr-bli-binding-kinetics
description: "Review SPR and BLI phase, reference and unit handling and check global association and dissociation rate fits."
---

# Review SPR and BLI binding kinetics

Choose the requested artifact: phase/reference audit, equilibrium affinity estimate, kinetic fit, or interpretation of fitted rates. Missing kinetic information can limit the rate claim while allowing an audit or justified equilibrium analysis. Do not generalize the historical synthetic full-phase fitter's input rules to every review.

Preserve cycle/sensor identity, concentrations and units, time units/grids, capture/loading conditions, buffer and blank/reference handling, phase boundaries and native response units (SPR RU or BLI nm). Establish prior corrections before subtracting again. Match controls to the acquisition context; document absent controls and consequences rather than manufacturing a reference. Blank concentration zero is legitimate. Check finite observations, increasing usable time within phases and concentration assignments before fitting.

For supported reversible 1:1 kinetics, fit concentrations jointly with shared kon and koff and justified global or sensor-specific capacity/baseline terms. Concentration in M and time in s yield kon in M^-1 s^-1, koff in s^-1 and Kd = koff/kon in M. Association has kobs = kon*C + koff; dissociation decays from the response at its own phase start. Record time origins, offsets and excluded injection transients. Equilibrium response can estimate Kd only when equilibrium and the binding model are justified; it does not identify kon and koff separately. An adequate dissociation-only segment can support a conditional apparent koff, not kon or kinetic Kd without additional information.

Inspect residuals by phase/concentration, uncertainty and alternative plausible fits. Assess concentration/time coverage and sensitivity to loading, transport, rebinding or drift when relevant. Held-out concentrations or independent replicates strengthen verification when available; do not invent them or demand new experiments for a bounded audit. Flat/short dissociation, systematic residuals, unstable or boundary estimates warrant a limited/apparent rate claim, a justified bound or no rate estimate. Optimizer success alone does not establish a precise koff. Do not force a complex model without discriminating data.

For a single exponential, residence time tau = 1/koff differs from dissociation half-life ln(2)/koff. Keep both model-conditional. Only when connecting kinetics to pharmacodynamics, consult the residence-time source discussion: in-vitro rates alone do not establish duration, dose or efficacy; exposure, occupancy, kon, turnover and rebinding affect interpretation. No clinical recommendation follows from this skill.

Return the phase/correction audit and, for fits, model, units, fitted ranges, sharing constraints, residual diagnostics, uncertainty method, usable claims and limitations. Distinguish native SPR phase review from synthetic SPR/BLI rate-recovery evidence.

Read [source decisions and limits](../../../../references/guide-4ea4af16631f92e1.md) and [public source metadata](../../../../citations/by-skill/spr-bli-binding-kinetics.md) for bounded read scope. [Preserved baseline](SKILL.md) retains prior qualification and evidence; no new scientific accuracy is established.

Execution and site details remain separate: [public source metadata](../../../../citations/by-skill/spr-bli-binding-kinetics.md) · [public source metadata](../../../../citations/by-skill/spr-bli-binding-kinetics.md). This grants no installation or execution authorization.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/spr-bli-binding-kinetics.md)
