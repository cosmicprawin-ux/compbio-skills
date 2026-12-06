---
name: protein-model-selection
description: "Select or interpret an existing protein language model for sequence embeddings, annotation support or structure lookup, with model and artifact provenance."
---

# Protein model selection

1. Identify the required output. Residue embeddings, sequence embeddings, residue-level scores and predicted coordinates have different contracts. Check sequence identity, alphabet, input length, and the release-specific output shape before choosing a model. Use a checkpoint-compatible SDK for model calls.
2. Attach the checkpoint and tokenizer revisions to any embedding artifact. For sequence-level pooling, document the exact residue mask and handling of padding, special tokens and long sequences. Preserve input IDs and sequence checksums. Compare embedding artifacts only after checking these fields and dimensionality.
3. Choose known-sequence embedding models for representations and a verified prediction method for coordinates. For annotation or similarity claims, state what the comparison supports and what direct evidence would validate it. When evaluating a representation, avoid sequence leakage by checking split or reference similarity appropriate to the task.
4. For a local test, start with a few permitted public examples and check labeled outputs, shape and failure behavior. Further runtime or data movement follows the user’s approved environment.

[Foundational ESM paper](https://doi.org/10.1073/pnas.2016239118) · [ESM applications survey](https://doi.org/10.1002/qub2.70013) · [Current ESM repository](https://github.com/Biohub/esm) · [ProtTrans repository](https://github.com/agemagician/ProtTrans)

Paper-derived decision provenance: [PLMFit and METL-Global bounded decisions](../../../../references/guide-5b712be7b72df3e3.md). These remain their published task/version scope; no new model evaluation is performed here.

Choose frozen features or adaptation using matched task-specific validation, sequence diversity, mutation-distance regime, label access, parameter fraction and resource budget. Keep simulation-pretrained signals and simulation distribution separate from experimental labels. Neither PLMFit model winners nor METL-Global results establish a universal optimum or validated evolutionary/biophysical fusion.

Return the chosen output contract, checkpoint/tokenizer identity, comparison conditions and remaining evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-model-selection.md)
