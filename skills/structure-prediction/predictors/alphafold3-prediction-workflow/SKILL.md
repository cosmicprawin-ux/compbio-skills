---
name: alphafold3-prediction-workflow
description: "Prepare and run a versioned AlphaFold3 biomolecular prediction and review same-sample structures, chemistry and confidence."
---

# AlphaFold3 complex prediction

Local AlphaFold3 JSON dialect, protein/nucleic-acid entities, CCD or user chemical components, bonds, seeds, and explicitly supplied or generated MSA/templates.

1. Choose the installed JSON dialect/version and record protein constructs, copies, ions, ligands, modifications and intended apo/holo difference.
2. Separate CPU alignment/template preprocessing from GPU inference. Distinguish omitted MSA/template fields from intentionally empty fields; never treat an empty-alignment smoke as the normal accuracy protocol.
3. Run the selected inference stage with the processed input, exact parameter variant, seeds and diffusion-sample settings preserved. Confirm the stage actually completed and retain the log and processed input with the output receipt.
4. Pair each seed/sample mmCIF with its full and summary confidence sidecars. Review atom/token axes, ligand identity, chain matching, clashes and the interpretation of ranking_score. Atom pLDDT arrays have an atom axis, while PAE has two token axes. In the documented convention, PAE[i,j] is uncertainty for token j after alignment on token i, so transposition changes the question. Use ranking_score to order predictions from the run, with its clash/disorder terms recorded, rather than interpreting it as an affinity, probability or calibrated accuracy measurement.

[Native output and confidence definitions](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md) describe per-seed/sample files and their axes. Verify these against the producing release.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/alphafold3-prediction-workflow.md) for architecture, release differences, examples and the tested boundary.

Earlier native AF3 runs plus fresh readback of archived SLC6A8 apo/holo coordinates and same-sample confidence. No new AF3 inference this wave.

Confidence does not establish binding or dynamics. A different ligand inventory is a different prediction task. Code, parameter and hosted-service terms are separate; existing authorized weights are reused.

Return the reviewed/processed input, parameter/database/cutoff lineage and per-seed/sample structure/full-confidence/summary pairing. Keep empty-alignment smoke results separate from normal MSA/template use. Confidence and composition checks remain useful for archived outputs without rerunning inference.

## Release-sensitive decision checks

Record code release and parameter variant separately. AF3 code v3.0.3 became Apache 2.0 on 2026-06-09; model-parameter and output terms remain separate. The pinned README distinguishes original, SynthID-watermarked and leaving-atom fine-tuned parameter variants: do not silently substitute one for another. The latest inspected stable code release is v3.0.5 (2026-10-30), with input/chain-order, CCD-cache and confidence chain-ID fixes. Recheck processed inputs and same-sample chain axes when migrating; retain original receipts. These code fixes do not establish a new model or a local accuracy improvement.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/alphafold3-prediction-workflow.md)
