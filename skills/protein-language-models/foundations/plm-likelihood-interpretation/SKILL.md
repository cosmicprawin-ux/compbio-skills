---
name: plm-likelihood-interpretation
description: "Interpret protein model probabilities and likelihood ratios with their objective, conditioning, normalization and validation endpoint."
---

# Likelihood interpretation

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Write the probability or score being evaluated and specify masked, causal, sequence-reconstruction or backbone conditioning.
2. Keep total likelihood, per-residue means, pseudo-likelihood and WT-relative differences explicit, especially for insertions or deletions.
3. Use measured endpoint data to establish a biological direction, scale or decision threshold. Report calibration fit and held-out uncertainty where measured.

## Practical reference

Read [public source metadata](../../../../citations/by-skill/plm-likelihood-interpretation.md) for concrete definitions, checks and examples.

The masked-score check validates a dimensionless conditional ratio. Its numerical sign alone supplies no measured stability or binding-energy unit.

Read the [model guide](../../../../references/guide-57e12f75ff7309b6.md) to choose a matching objective and input contract.

## Additional decision checks

- For mutation folding versus binding/conformational cycles, read [Mutation folding versus binding/conformational cycles](../../../../references/guide-2b74ddae1c1b9ce8.md). Declare whether the cycle concerns folding, ligand binding, association or two folded conformations.
- For evaluation leakage and score calibration, read [public source metadata](../../../../citations/by-skill/plm-likelihood-interpretation.md). Separate exact duplicates, homology/family groups, assay dependencies, retrieval prompts and possible pretraining exposure.

These checks preserve the original native/evidence scope.

## Practical contract and result

Other mutations, homolog retrieval, supplied structures and annotations are conditioning inputs. A sum of multi-mutant marginal scores does not automatically equal a joint sequence likelihood difference. Return the mathematical score and available context in dimensionless units, or a separately supported endpoint-specific conversion; preserve label/sign/unit and calibration data provenance.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/plm-likelihood-interpretation.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-likelihood-interpretation.md)
