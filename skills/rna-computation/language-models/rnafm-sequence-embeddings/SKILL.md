---
name: rnafm-sequence-embeddings
description: "Extract fixed RNA-FM per-nucleotide and pooled embeddings with local checkpoint validation, token/mask maps and export readback."
---

# RNA-FM sequence embeddings

Use for a fixed RNA-FM ncRNA sequence encoder and per-nucleotide/pooled embedding export. A gene-expression matrix, protein sequence, mRNA-FM codon model or RNA3D predictor needs a different workflow. Embedding distances alone do not establish functional effects or biological accuracy.

Require sequence/source IDs, molecule/orientation, supported alphabet, modification/canonicalization policy and length limits. Preserve accession/version and biological versus controlled provenance. Validate before tokenization; reject empty input, duplicate IDs, unsupported characters, implicit truncation and undeclaredDNA/T substitution.

Use eval mode and inference-only execution with explicit device/dtype/threads. RNA-FM is a pretrained masked encoder; no weights are updated. Loading or finite outputs are readiness evidence, not a downstream accuracy benchmark.

Inspect the actual alphabet. Save an explicit1-based nucleotide↔0-based token-index map. Token support does not validate every ambiguity or modification biologically.

Exclude BOS, EOS and PAD from pooling; the qualified mean uses float64 accumulation over native float32 residue vectors. Reload with allow_pickle=False and require exact array/identity preservation. Independently compare solo versus padded-batch valid residues under declared numerical tolerances.

The worked batch has one public canonical76nt RNA, a controlled9nt sequence and a controlled76nt substitution:161base rows, not three independent biological samples. There are99,521,546 model parameters and640-dimensional representations; raw shape is3×78×640 including specials/padding.

Any later predictive study needs appropriate labels, family/study leakage controls, simple baselines and independent validation.

Consult [public source metadata](../../../../citations/by-skill/rnafm-sequence-embeddings.md), [portable execution](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/rna-computation/execute-rnafm-sequence-embeddings/SKILL.md) and the track results before reusing the method.

The retained 640-dimensional exports qualify masked-encoder mechanics only; model token support, generic attention and embedding distance do not validate modified chemistry, contacts or functional prediction.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rnafm-sequence-embeddings.md)
