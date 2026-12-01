---
name: structure-generation-task-intake
description: "Route an existing structure request to prediction, cofolding, ensemble sampling, backbone or sequence design, refinement, or docking using its actual inputs and output."
---

# Structure-generation task intake

Identify what is fixed and what must be generated before choosing a stage. Record the requested biological object/observable, available sequence, coordinates and chemistry, chain/copy counts, apo/holo state, covalent links and fixed regions. Bind ligand graph, stereochemistry, protonation and tautomer when a ligand is involved.

Use the task contract to route:
- Fixed sequence/composition, missing coordinates: structure prediction or cofolding, if the released interface supports that composition.
- Multiple conformers requested: sampling with declared conditioning and sample semantics. Alternate static predictions alone do not establish dynamics, populations or kinetics.
- New backbone with fixed motif/context: backbone generation; preserve residue/atom maps and continue to compatible sequence design when needed.
- New sequence on a supplied backbone: sequence design. A poly-Gly generated backbone is not a completed sequence design.
- Supplied structure to improve: refinement with the changes and acceptance evidence named.
- Ligand pose in a supplied receptor: docking, with receptor flexibility and coordinate frame declared.

Stages can be combined when supported by the actual release. Record which identities each stage changes; do not infer support from a shared model family or the word diffusion. Keep model/version, requested artifact and available runtime evidence explicit. An intake can finish as a reviewed specification when execution is unavailable.

Choose checks that match the artifact. Confidence, geometry, reference accuracy, designability, affinity and experimental function answer different questions. For matched comparisons, retain native selection rules and coordinate/condition mapping; see [public source metadata](../../../../citations/by-skill/structure-generation-task-intake.md). Read [molecular-generation decisions](../../../../references/guide-5e805259c40eae27.md) only when the task actually generates/evaluates small molecules; known-active recovery and chirality checks are not prerequisites for ordinary protein prediction.

Return the selected stage(s), bound inputs/conditions, output and completion checks, and any unsupported interface or evidence gap. [public source metadata](../../../../citations/by-skill/structure-generation-task-intake.md) retains archived details. [public source metadata](../../../../citations/by-skill/structure-generation-task-intake.md) is separate; this revision adds no runtime or accuracy qualification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/structure-generation-task-intake.md)
