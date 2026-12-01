---
name: esmfold2-prediction-workflow
description: "Prepare ESMFold2 protein features on CPU, use the exact compatible ESMC backbone and export a bounded native GPU prediction."
---

# ESMFold2 CPU staging and GPU inference

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

The checked profile is one canonical protein sequence with native heavy-atom features, matched full-release folding and ESMC-6B checkpoints.

1. Resolve the folding and language-backbone revisions together. Read prior validation flags literally: GPU placement is not a forward pass.
2. Prepare native single-chain protein tensors using protein_utils on CPU; import the GPU-dependent model module only inside a GPU allocation.
3. Load both cached checkpoints offline. Record kernel backend, dtype, loops, sample count and diffusion steps; keep reduced smoke settings separate from quality runs.
4. After CUDA completion verify finite coordinates/confidence, restore native export metadata, save PDB/tensors and read residue/atom identities back.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/esmfold2-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

This is a reduced engineering smoke, not default-quality inference.

This profile establishes only the named single-chain helper and checkpoint combination. Do not infer support for arbitrary ligand complexes or biological accuracy from a tiny forward smoke. The inspected runtime confidence head produces atom-axis pLDDT and averages it onto the token axis as `plddt`, both on 0..1. The native protein exporter uses this token average for each retained atom of that token in the B-factor column. It selects the first batch and first coordinate sample, so export each chosen sample with its matching confidence explicitly when retaining multiple predictions. Confidence coloring expecting 0..100 needs an explicitly labeled separate copy, with the averaging and selected sample preserved.

## Additional decision checks

- For operational depth of documented predictors, read [public source metadata](../../../../citations/by-skill/esmfold2-prediction-workflow.md). Distinguish installed/importable assets, successful model load, native forward, export/readback and default-quality inference.

These checks preserve the original native/evidence scope.

## Practical contract and result

Keep the observed installed-source snapshots as the reproducibility anchor for this historical Biohub-fork profile. Raw upstream URLs at the distribution-declared revision returned 404; package metadata alone does not establish exact upstream-byte equivalence. Native sample_atom_coords/pLDDT exports require feature-axis metadata. The historical chignolin smoke used one loop, one sample and 16 diffusion steps for 10 residues / 76 heavy atoms. Return native coordinates/tensors plus identity/confidence readback; any 100x pLDDT visualization copy is separately labeled and does not calibrate confidence.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/esmfold2-prediction-workflow.md) records changes and actual inspected sources; the public citation page supplies source context.

## Release-sensitive decision checks

Keep the historical single-chain smoke exactly scoped, while distinguishing it from newer documented interfaces. The inspected HF ESMFold2 and Fast cards specify a September 2021 data cutoff; Fast is single-sequence and not MSA-conditioned. The esm v3.4.2 release (2026-10-30) separately announces a 2025-cutoff ESMFold2 model; v3.5.0 (2026-11-18) adds execution modes. Record the actual checkpoint, cutoff, SDK/interface, ESMC backbone, precision/backend and mode together. Do not infer checkpoint cutoff from package version, transfer exporter confidence scaling, or claim biomolecular-complex/native-quality qualification from the retained ten-residue smoke. Hosted SDK features require their separate current authorization and cost boundary.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/esmfold2-prediction-workflow.md)
