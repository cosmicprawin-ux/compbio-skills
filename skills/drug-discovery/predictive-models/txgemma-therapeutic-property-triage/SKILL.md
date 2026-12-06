---
name: txgemma-therapeutic-property-triage
description: "Run and interpret open-weight Google TxGemma ADMET, toxicity and therapeutic property predictions with TDC prompt templates, domain applicability checks and HAI-DEF weight terms."
---

# TxGemma Therapeutic Property and ADMET Triage

Use Google's open-weight **TxGemma** (`2B`, `9B`, `27B` Predict and Chat variants) locally for rapid therapeutic ADMET, toxicity, and binding triage while enforcing standardized SMILES, exact TDC prompt templates, and domain-calibration boundaries.

## Decision Procedure & Commands

1. **Respect licensing & choose the right variant:** TxGemma companion code is **Apache 2.0**, while model weights on Hugging Face (`google/txgemma-{2b,9b,27b}-predict`, `google/txgemma-{9b,27b}-chat`) are governed by Google's **Health AI Developer Foundations (HAI-DEF)** terms (keep weights outside MIT code repos; never use predictions for clinical/regulatory decisions). Use **`-predict`** checkpoints for structured Therapeutics Data Commons (TDC) property scoring and **`-chat`** checkpoints for conversational reasoning.
2. **Standardize SMILES and match exact TDC prompt formatting:** TxGemma-Predict was trained on specific TDC prompt templates—altering the prompt format or passing unstandardized salt-containing SMILES degrades accuracy sharply.

```python
from rdkit import Chem
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# 1. Canonicalize & desalt input SMILES first:
mol = Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
can_smi = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)

# 2. Load pinned local TxGemma checkpoint (or serve GGUF via local llama-server):
model_id = "google/txgemma-9b-predict"
tok = AutoTokenizer.from_pretrained(model_id, local_files_only=True)
model = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=torch.bfloat16, device_map="auto", local_files_only=True)
# Use exact TDC task prompt template (e.g., BBB_Martins, AMES, hERG, ClinTox, Lipophilicity_AstraZeneca):
prompt = f"Instructions: Answer the following question about drug properties.\nContext: ...\nQuestion: Given the drug SMILES {can_smi}, predict whether it crosses the blood-brain barrier (A) No (B) Yes.\nAnswer:"
out = model.generate(**tok(prompt, return_tensors="pt").to(model.device), max_new_tokens=8, do_sample=False)
print(tok.decode(out[0], skip_special_tokens=True))
```

3. **Check domain applicability & calibrate against assay controls:** Compare query scaffolds against the TDC training set (Tanimoto Morgan fingerprint similarity); low similarity (`< 0.4`) or out-of-domain modalities (macrocycles, PROTACs, covalent warheads, biologics) require explicit uncertainty warnings and experimental confirmation.

## Sanity Ranges & Worked Checks

| Check / Parameter | Expected Contract | Failure / Caveat |
| --- | --- | --- |
| Checkpoint choice | `-predict` (`2B/9B/27B`) for TDC endpoints; `-chat` (`9B/27B`) for dialogue | Mixing prompt styles degrades `-predict` accuracy |
| Decoding settings | `do_sample=False` (`temperature=0`) for deterministic scoring | Stochastic sampling introduces uncontrolled label flips |
| Chemical scope | Standard small-molecule drug-like SMILES (desalted, canonical) | Metal complexes, salts, mixtures, and macrocycles are largely OOD |
| Scaffold applicability | Nearest-neighbor Morgan Tanimoto `>= 0.4–0.5` to benchmark domain | Novel chemotypes lack calibrated probability guarantees |
| Clinical / regulatory scope | Early-stage computational triage only | NOT a substitute for wet-lab ADMET/hERG/Ames assays or clinical guidance |

## Stop / Reject Conditions

- **Reject** feeding unstandardized salt mixtures, invalid SMILES, or ad-hoc paraphrased prompts into `txgemma-*-predict` when comparing against TDC benchmarks.
- **Reject** claiming validated drug safety, non-toxicity, or clinical efficacy from TxGemma outputs alone (and never redistribute HAI-DEF weights inside MIT repos).
- **Stop** when evaluating PROTACs, covalent inhibitors, or metal-containing ligands without flagging out-of-domain chemistry.

## Acceptance Output

Return exact TxGemma model ID/quantization, TDC task template name, canonical isomeric SMILES, deterministic output/log-prob score, nearest-neighbor domain applicability caveat, and HAI-DEF non-clinical notice.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/txgemma-therapeutic-property-triage.md)
