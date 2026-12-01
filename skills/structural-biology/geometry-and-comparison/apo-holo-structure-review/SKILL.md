---
name: apo-holo-structure-review
description: "Look up, plan or review protein structure prediction for apo and ligand-bound states, including confidence, local geometry and experimental comparisons."
---

# Apo/holo structure review

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Separate archival lookup, prediction from a known sequence, and comparison of existing models. Record exact sequence, chain/assembly, model and input revisions. Document the intended chemical state. For a holo comparison, require an explicit ligand identity and check that the selected method represents it. For an experimental entry, verify bound entities and sample annotations. For a prediction, record the explicit ligand input or omission.
2. Use AlphaFold DB for existing models and the method’s supported input types for new work. Compare identical constructs and sequences where possible. When alignment requires a common subset, report what was omitted and why. Record ligand component, charge, stereochemistry, covalency where applicable, and binding-site correspondence.
3. Interpret local confidence and relative-position or interface uncertainty using the method’s documented confidence fields. A high local score supports confidence in local geometry. Domain orientation, contact plausibility and docking geometry require their own checks. Compare pocket residues, contacts and ligand geometry separately from global backbone similarity. Report whether the conclusions rely on a prediction, a visual observation, or a measured reference.
4. A ligand-free prediction input does not establish an experimentally apo conformation. The AlphaFold 3 paper reports examples where both ligand-free and ligand-containing inputs predict the same closed state. Multiple AF3 seeds do not approximate a solution ensemble, so conformational populations, kinetics and a ligand-induced transition require separate evidence. Check stereochemistry and clashes explicitly even for a highly ranked output.
5. Where access is needed, verify release, installed runtime, and model-weight terms for that exact mode before preparing an execution plan.

[AlphaFold 2 paper](https://doi.org/10.1038/s41586-021-03819-2) · [AlphaFold 3 paper](https://doi.org/10.1038/s41586-024-07487-w) · [AlphaFold 3 documentation and terms](https://github.com/google-deepmind/alphafold3) · [AlphaFold DB confidence guide](https://alphafold.ebi.ac.uk/faq)

## Additional decision checks

- For structure/ligand comparison and confidence calibration, read [public source metadata](../../../../citations/by-skill/apo-holo-structure-review.md). Compare matched constructs, compositions and resolved atom/residue masks under a declared fit.

These checks preserve the original native/evidence scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/apo-holo-structure-review.md)
