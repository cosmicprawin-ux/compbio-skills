---
name: rosetta-relax-and-scoring
description: "Configure restrained or unrestrained Rosetta relaxation and interpret matched decoy score files under a pinned scorefunction."
---

# Rosetta relaxation and score review

Prepared pose, scorefunction/database revision, constraints/reference pose, movable regions, seed and decoy count.

1. Choose whether the task is local cleanup, restrained refinement or broader exploration; record movable sidechains/backbone and the reference for coordinate constraints.
2. Use explicit residue parameters, scorefunction weights and protocol options; preserve an input copy and a new output prefix.
3. Record seed/decoy identity and pair each coordinate output with its own score row and constraint/protocol metadata.
4. Parse score columns by header names, reject malformed/nonfinite rows, and compare like protocols before selecting a decoy. Review clashes and structural displacement alongside energy.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/rosetta-relax-and-scoring.md) for architecture, release differences, examples and the tested boundary.

Preserve coordinate_constraint and protocol totals separately from unconstrained rescoring. Backbone Cα displacement was 0.0925 Å; ref2015 scores were 32.678 before and −231.033 after in Rosetta units. This is local cleanup evidence, not convergence or experimental accuracy.

## Additional decision checks

- For rosetta protocol and score interpretation, read [public source metadata](../../../../citations/by-skill/rosetta-relax-and-scoring.md). Record scorefunction/database, residue parameters, constraints, movable regions, seed and decoy identities.

Keep protocol/constrained totals distinct from matched independent unconstrained rescoring: the documented context's constrained total was −224.606, while matched ref2015 scores were 32.678 before and −231.033 after. Return each decoy's coordinate/score/protocol identity and displacement/clash review. A favorable score change does not establish convergence, affinity or experimental accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rosetta-relax-and-scoring.md)
