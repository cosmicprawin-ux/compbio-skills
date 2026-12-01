---
name: reaction-qmmm-free-energy-validation
description: "Validate QM/MM reaction paths, free energies and rate interpretations beyond quantum-region selection."
---

Use after chemical/QM-region preparation when testing enzyme reaction mechanisms, reaction free energies or barriers. This extends prior QM/MM preparation into path, sampling, method and kinetics validation.

## Inputs and outputs
Require balanced reactant/product hypotheses with atom mapping, proton/electron transfers, total and QM-region charges, multiplicity, protonation alternatives, cofactors, MM force field, quantum method/basis/dispersion, embedding, link boundary and environment conditions. Output mechanism alternatives, stationary-point/path evidence, sampled free-energy profiles, convergence/method sensitivity and conditional kinetic interpretation.

## Procedure
1. Enumerate chemically plausible competing mechanisms and protonation/spin states before selecting a favorable path. Check atom/electron balance, integer charge, multiplicity parity, metal oxidation assumptions and substrate/cofactor identities. A parity check is necessary but not enough to identify the electronic state. Record actual method/version, basis/ECP, dispersion, SCF convergence and charge source. A blank method or unknown charge cannot be filled from a plausible default.
2. Equilibrate relevant enzyme conformations and waters; inspect multiple independent conformers and active-site hydrogen-bond networks. Test quantum-region and boundary sensitivity along the reaction, not only in the reactant. Keep the difference between mechanical, electrostatic and polarizable embedding explicit. Avoid placing boundaries across strongly participating conjugation or charge transfer without justification.
3. Optimize endpoint and candidate transition structures using declared constraints and gradient criteria. Validate frequency character and reaction connectivity: a first-order saddle has one relevant unstable mode; follow IRC/relaxed paths where applicable. A maximum on a constrained scan is not automatically a transition state, and a minimized potential-energy barrier is not a sampled activation free energy.
4. Define reaction collective variables that distinguish proton/bond transfer and relevant solvent/protein rearrangements. Obtain paths with an appropriate method (for example constrained scans, strings or nudged elastic bands) before free-energy sampling. Inspect alternative pathways and hidden barriers. Do not label a guessed coordinate a validated mechanism from a smooth profile alone.
5. Compute free-energy profiles with justified constrained/umbrella/metadynamics or other sampling; unbias correctly and assess window overlap, independent starts, forward/reverse consistency, convergence and state coverage. Include relevant restraints, standard-state/Jacobian corrections, proton chemical potential and nuclear quantum effects where required. High-level corrections/reweighting require phase-space overlap; a few single-point energies do not guarantee corrected free energies.
6. Check quantum-method/basis/region and conformer sensitivity, outlier SCF states and reference calculations where affordable. Distinguish electronic energy, enthalpy, equilibrium reaction free energy and activation free energy, with units and temperature. Model numerical convergence is separate from method accuracy and agreement with experiments.
7. Interpret rates conditionally: TST k=(kBT/h) exp(-DeltaG_dagger/RT) for a molar barrier, with transmission/dynamical and tunnelling corrections stated separately. Do not infer kcat directly unless chemistry is rate-limiting under the experimental state and kinetic model. Binding, conformational gating, protonation, product release and reversibility can control measured turnover; Km is not generally Kd. Compare isotope effects or matched reaction trends when meaningful, and keep assay pH/temperature/source explicit.

## Stop and checks
Reject malformed/bool/nonfinite charge, multiplicity, barrier or temperature, blank methods and missing atom/proton balances. Preserve unresolved mechanism and rate-limiting-step uncertainty. Synthetic electron-parity, RT barrier/rate-ratio and sequential chemistry/release controls here validate contracts and algebra only; no native electronic-structure calculation, reaction path, QM/MM MD or enzyme-rate accuracy has been demonstrated.

## Evidence and execution

See [public source metadata](../../../../citations/by-skill/reaction-qmmm-free-energy-validation.md) and the exact paragraph/hash locators in [public source metadata](../../../../citations/by-skill/reaction-qmmm-free-energy-validation.md). Source retrieval limitations are part of the evidence.

Source materials and tools retain their own rights.

## Sequential QM/MM environment sampling

Distinguish the review’s QM/MM-FE from its sequential QM/MM-MFEP scheme. QM/MM-FE first optimizes a reaction path on the potential-energy surface by alternating MM minimization with fixed QM atoms and QM optimization with fixed MM atoms; free-energy sampling follows that path optimization. Sequential QM/MM-MFEP instead alternates MD sampling of the MM environment at a fixed QM structure with QM optimization over that finite MM ensemble, updating the reference structure/energy representation in subsequent cycles. Record which surface is optimized and which coordinates are sampled. Assess environment/charge response and convergence across those cycles. Convergence of an optimizer on one frozen MM ensemble establishes only that conditional optimization; it does not establish that the environment was adequately sampled. This is a method-specific alternative to direct concurrent sampling, not permission to replace environment sampling with a few static corrections. Retain reaction-coordinate/Jacobian and quantum-method sensitivity checks; the review's sampling durations are examples rather than universal requirements. No implementation or native QM/MM calculation was added.

[Primary-source version, exact locators and limits](../../../../references/guide-34b5b120240de91a.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/reaction-qmmm-free-energy-validation.md)
