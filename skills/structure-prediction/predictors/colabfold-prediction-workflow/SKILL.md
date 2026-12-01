---
name: colabfold-prediction-workflow
description: "Use ColabFold batch prediction with explicit local or server MSA provenance, model family, chain pairing and output provenance."
---

# ColabFold alignment and prediction

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

FASTA, supported multichain encoding or supplied A3M; versioned local database or a declared public MSA service; prediction options.

1. Resolve whether this task needs alignment search, inference from an existing A3M, or both.
2. Validate query sequences, chain separators/copies, MSA query row and template cutoff before batching.
3. Use the installed colabfold_batch interface and record model type, seeds, recycle/relax options and retrieval provenance.
4. Pair ranked structures with native JSON/Pickle score artifacts and preserve whether coordinates are relaxed or unrelaxed.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/colabfold-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Upstream server examples transmit sequences. Use already available alignments/local search when that is the authorized setup; do not treat server availability as a reproducible database snapshot.

## Additional decision checks

- For operational depth of documented predictors, read [public source metadata](../../../../citations/by-skill/colabfold-prediction-workflow.md). Distinguish installed/importable assets, successful model load, native forward, export/readback and default-quality inference.

These checks preserve the original native/evidence scope.

## Practical contract and result

Return an input/MSA receipt and the requested prediction outputs separately: chain/copy encoding, query-first alignment, database or declared service identity, template cutoff, AF2-family/model settings, structures and matching native confidence/ranking artifacts. Preserve relaxed versus unrelaxed coordinates and trusted-source serialization handling. A public service is an evolving input provider and transmits the submitted sequence; existing A3M/local search are valid alternatives when supported by the installed release.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/colabfold-prediction-workflow.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/colabfold-prediction-workflow.md)
