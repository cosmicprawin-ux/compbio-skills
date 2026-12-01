---
name: esmfold-prediction-workflow
description: "Run or review original ESMFold single-sequence predictions with its ESM2 backbone, folding head and explicit chain/pooling semantics."
---

# Original ESMFold structure prediction

Protein sequence(s), exact ESMFold release and backbone weights, recycling/chunking settings and documented multichain linker behavior if used.

1. Check that the installed package is the legacy fair-esm ESMFold line, not newer esm SDK/ESMFold2.
2. Validate amino-acid normalization, length and any chain/linker mapping before inference.
3. Use the documented native loader; record chunking, precision, recycle count and CPU offload choices with the output.
4. Review PDB confidence fields and residue mapping; preserve which scores came from the folding model.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/esmfold-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

Do not assume support for arbitrary small-molecule cofolding. This skill is documentation-backed; current runtime availability is an execution capability to verify.

## Additional decision checks

- For operational depth of documented predictors, read [public source metadata](../../../../citations/by-skill/esmfold-prediction-workflow.md). Distinguish installed/importable assets, successful model load, native forward, export/readback and default-quality inference.

Return the legacy ESMFold release/backbone, sequence/linker map, native output and exporter confidence semantics when available. ESMFold2 and current multitrack esm SDK are different systems. Historical retirement of one local installation is runtime provenance, not a universal scientific limitation of original ESMFold.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esmfold-prediction-workflow.md)
