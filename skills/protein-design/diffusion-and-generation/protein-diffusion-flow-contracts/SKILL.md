---
name: protein-diffusion-flow-contracts
description: "Specify diffusion and flow matching paths, objectives, manifolds, noise schedules and sampling controls for protein or ligand generative methods."
---

Use this to reason about or implement established generative mechanics. Identify the state space and trained prediction target before changing a sampler. Do not choose a method solely from a model name or claim that every flow sampler is faster or every diffusion sampler is stochastic.

1. Record whether the state is Cartesian atom positions, residue frames, torsions, categorical sequence, or a product space. Specify units, centering, masks, backbone atom ordering, rotation convention and time direction.
2. Write the conditional path and target: score, epsilon, clean endpoint, velocity or categorical transition rates. Keep the training objective, probability path and numerical sampler distinct. Changing the target parameterization requires the matching analytic conversion and weighting.
3. For SO(3), preserve orthogonality, positive determinant and tangent/manifold conventions. A Euclidean matrix lerp is not a rotation path. For periodic torsions use their circular geometry. A ligand translation/rotation/torsion process is not an all-atom unconstrained protein backbone process.
4. Validate endpoints, finite-difference velocity targets, schedule monotonicity/moments, centering and solver tolerance on bounded controls before a native learned-model check. Describe the oracle separately from a learned vector field.
5. Read [mechanics and method boundaries](../../../../references/guide-2976ebaab3d00830.md). Return a state/path/objective/sampler contract, the numerical checks and remaining native-model gates.

Validate any chosen SO(3) interpolation, endpoint-conditioned path or VP-noise arithmetic under its stated mathematical convention. An oracle path with both endpoints is not learned generation. A text contract supplies no numerical runner, report writer or trained FrameFlow/RFdiffusion implementation.

## Practical contract and result

For the retained linear control, t=0 is noise and t=1 is data, z_t=(1-t)a+t*b and the conditional velocity is b-a. Other releases can reverse time. The inspected FrameDiff formulation uses nanometer translations, whereas the inspected FrameFlow corruption code scales its centered Gaussian from nm to Å and labels trans_1 in Å; normalization must follow the actual implementation. FrameFlow diffuse_mask=1 means diffuse, so convert explicitly from fixed-site masks. A solver given both endpoints is an oracle plumbing check; straight training interpolants do not guarantee one-step learned generation. Return state, time direction, target conversion/weighting, manifold convention and numerical versus learned-model evidence.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/protein-diffusion-flow-contracts.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-diffusion-flow-contracts.md)
