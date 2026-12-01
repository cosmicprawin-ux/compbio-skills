---
name: plm-training-input-runtime
description: "Validate model-specific protein tokenization, language loss, padding, precision and checkpoint/runtime compatibility before training or resuming a PLM."
---

Read [public source metadata](../../../../citations/by-skill/plm-training-input-runtime.md). Masked-token ESM2/ESMC objectives, ProtT5 denoising pretraining, Ankh sequence modeling and an extracted encoder used for supervised prediction are different operations. A pooled encoder head does not require an autoregressive next-token loss.

Validate normalization and tokenizer behavior on short, ambiguous and overlength proteins using the exact installed tokenizer and model revision. Retain residue-to-token mapping; exclude special/pad tokens from residue pooling/loss, distinguish unknown residues from missing labels, and preserve task units. ProtT5 whitespace/U-Z-O-B replacement conventions and Ankh split-into-words tokenization are model-specific; verify their actual card/backend rather than applying globally. Window coordinates, overlap combination and label mapping belong in the result. Truncation changes context and must enter cache/provenance.

Start with a finite FP32 forward/backward and explicit parameter audit. Record package versions, resolved module paths, device, dtype, attention implementation, batch size and length. Distinguish weight storage, autocast compute and optimizer-state precision. Test supported autocast/GradScaler behavior under the chosen device; CPU BF16 smoke tests do not validate CUDA FP16, BF16 or bitsandbytes.

For resume, save and restore model/adapter/head, optimizer, scheduler/scaler where used, RNG, progress, data/split identities and software configuration. Load tensor-only trusted local artifacts where supported, check missing/unexpected keys and output identity; retain original files. A successful model reload is separate from restored optimizer state and from equivalent resumed training trajectory.

Refuse unsupported PEFT/quantization/compiled-kernel combinations with a precise report. Do not install packages or fetch model weights implicitly. Read [public source metadata](../../../../citations/by-skill/plm-training-input-runtime.md) for installed limits; ESMC/ProtT5/Ankh adaptation remains source-guided until a real compatible model forward/update/reload is demonstrated.

## Practical contract and result

fair-esm and EvolutionaryScale/Biohub packages can share the esm import namespace, so record the resolved module file and backend. Official PEFT/Transformers documentation snapshots are not installed-package receipts. The CPU control used a randomly initialized two-layer width 32 native ESM2 architecture, not a pretrained tiny checkpoint; masked loss/update/reload and CPU BF16 do not validate pretrained adaptation or CUDA kernels. Return tokenizer/label alignment, objective, precision by component, trainable audit and loaded/restored-state evidence.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/plm-training-input-runtime.md) records changes and actual inspected sources; the public citation page supplies source context.

## Checkpoint loading across PyTorch versions

PyTorch2.6 defaults torch.load to weights_only=True when pickle_module is omitted. An older checkpoint containing Python objects can therefore fail under a new loader even when tensor shapes match. Inspect the trusted artifact format and supported loader explicitly; do not globally disable restricted loading to make an unknown file work. Preserve exact backend and missing/unexpected-key diagnostics. Loading compatibility and restored optimizer/RNG trajectory remain separate checks. [Versioned serialization semantics](https://docs.pytorch.org/docs/2.6/notes/serialization.html).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/plm-training-input-runtime.md)
