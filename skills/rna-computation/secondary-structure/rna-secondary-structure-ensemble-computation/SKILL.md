---
name: rna-secondary-structure-ensemble-computation
description: "Compute and review canonical RNA MFE, ensembles, base-pair probabilities and hard constraints with explicit model assumptions."
---

# RNA secondary structure and ensembles

Use for canonical-sequence secondary thermodynamics: MFE, partition-function ensembles, pairing probabilities and explicitly supported hard constraints. Keep secondary pairing,3D geometry and experimental structure validation separate.

Require a declared RNA sequence, canonicalization/modification policy, temperature, parameter set, salt/model settings, linear/circular assumption and constraints. The bounded profile accepts canonicalACGU for folding. Ambiguous or chemically modified bases need an explicit compatible treatment rather than silent substitution. Canonical parent bases from1EHZ do not parameterize its14 chemical modifications.

Pin native ViennaRNA2.7.0 and record Turner2004 parameters, temperatureC, native salt-model value, dangles, noLP, gquad and minimum loop size. Different options define different ensembles. Native API/documentation versions may differ; inspect the actual binding before copying a current example.

Run MFE and evaluate that same structure under the same fold compound. For the partition function, rescale with the MFE as documented, then compute ensemble free energy and BPPs. Preserve native triangular indexing and export a clearly labeled symmetric residue matrix plus unpaired probabilities. Check finite values, zero diagonal, symmetry, pairing-row sum≤1 within numerical tolerance and model/position consistency.

MFE identifies one lowest-energy secondary structure; the ensemble can contain multiple structures. Ensemble free energy is≤MFE under a matching model. For energies in kcal/mol, the probability of a particular structure is exp((Fensemble−Estructure)/(R*T)), with R in kcal/(mol*K) and T in kelvin; per-particle energies instead use k_B*T. This is conditional thermodynamic ensemble probability, not a calibrated experimental-confidence score. Mean pair distance, centroid and unpaired probabilities summarize this conditional thermodynamic ensemble; they do not establish a unique physical fold.

Constraints change the admissible ensemble. The tested .x() profile usesx for forced unpaired positions and explicitly enforced canonical parentheses pairs, with matching sequence length and minimum loop size. Refuse incompatible/unsupported syntax rather than dropping constraints or pseudoknots. Confirm that native constrained outputs actually satisfy the requested pairs/unpaired positions.

Export input/model settings, MFE/ensemble/centroid summaries, native/symmetric probability arrays, constraint outcomes and the independently enumerated control. Preserve source citations and interpretation limits with every result.

Read [public source metadata](../../../../citations/by-skill/rna-secondary-structure-ensemble-computation.md), [portable execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/rna-computation/execute-rna-secondary-structure-ensemble/SKILL.md) and the track results before reusing the method.

## Practical result and retained limits

Bind the selected ViennaRNA release, parameter set, temperature, dangle/constraint modes and sequence/modification interpretation. dangles2 and dangles0 are different contracts. Compare any independent enumeration only under identical admissibility/energy settings. Preserve native triangular BPP indexing and declared symmetric/unpaired transformations. Retain floating outputs and tolerances; investigate rather than silently clamp numerical probability violations. A format/readback check does not establish modified-base thermodynamics, pseudoknots, experimental constraints, kinetics or biological structure accuracy.

## ViennaRNA mode-specific migration

Keep the native2.7.0 canonical-sequence result bound to its model settings. Before newly using constrained, modified-base, circular/G-quadruplex or suboptimal modes, inspect ViennaRNA2.8.0 (2026-11-06) corrections to constraint application, parameter reload and affected energies; fractional soft-constraint storage also changes. Pin the parameter file and exact constraints and repeat the relevant MFE/PF/BPP consistency checks after deliberate migration. This does not parameterize modifications represented only by canonical parent bases. [Official release notes](https://github.com/ViennaRNA/ViennaRNA/releases/tag/v2.8.0).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rna-secondary-structure-ensemble-computation.md)
