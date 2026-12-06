---
name: colabfold-prediction-workflow
description: "Use ColabFold batch prediction with explicit local or server MSA provenance, model family, chain pairing and output provenance."
---

# ColabFold Batch Alignment and Structure Prediction

Run `colabfold_batch` with explicit local vs remote MMseqs2 MSA provenance, exact multichain encoding, pinned AF2/Multimer model family, and paired rank-to-confidence readback.

## Decision Procedure & Commands

1. **Resolve MSA privacy & reproducibility policy before running:** Calling the default public MMseqs2 server transmits input sequences externally and is NOT a frozen database snapshot. For proprietary sequences or strict reproducibility, stage local `colabfold_search` (versioned UniRef30/ColabFoldDB) or pass a precomputed `.a3m` file directly.
2. **Validate FASTA / multichain formatting (`:` separator) and run `colabfold_batch`:**

```bash
# Multimer FASTA uses ':' between chains (e.g., >complex_id \n CHAINA_SEQ:CHAINB_SEQ)
# Step A (optional CPU local MSA): colabfold_search queries.fasta $COLABFOLD_DB msa_dir/
# Step B (GPU inference from precomputed A3M or local MSA):
colabfold_batch msa_dir/ out_cf/ \
  --model-type alphafold2_multimer_v3 \
  --num-recycle 3 \
  --num-seeds 1 \
  --pair-mode unpaired_paired \
  --amber --use-gpu-relax \
  --random-seed 42
```

3. **Pair ranked structures with native JSON score artifacts and inspect MSA depth (`Neff`):**

```python
import glob, json, numpy as np
for jf in sorted(glob.glob("out_cf/*_scores_rank_*.json")):
    d = json.load(open(jf))
    plddt = np.asarray(d["plddt"])
    print(jf.split("/")[-1], "mean_pLDDT:", round(float(plddt.mean()), 1),
          "pTM:", d.get("ptm"), "ipTM:", d.get("iptm"), "max_PAE:", round(float(np.max(d["pae"])), 1))
```

4. **Preserve relaxed vs unrelaxed coordinate provenance:** Record explicitly whether downstream docking/MD uses `--amber` relaxed PDBs or unrelaxed outputs, and verify chain order/boundaries after multimer prediction.

## Sanity Ranges & Worked Checks

| Metric / Setting | Typical Guidance | Caution / Pitfall |
| --- | --- | --- |
| `--model-type` | `alphafold2_ptm` (monomer) or `alphafold2_multimer_v3` (complex) | Leaving `auto` can switch weights silently between versions |
| MSA depth (`coverage.png` / `.a3m`) | `>= 30–100` effective sequences across target domain | Shallow MSA (`< 10` seqs) degrades fold and interface accuracy sharply |
| Mean `pLDDT` (`0–100`) | `> 90` high accuracy; `70–90` confident backbone; `< 50` disordered | Local confidence does NOT validate inter-domain orientation (check `PAE`) |
| Multimer `ipTM` (`0–1`) | `> 0.8` high interface confidence; `0.6–0.8` gray zone; `< 0.6` low | Interface score is NOT binding affinity (`Kd` / `ΔG`) |
| `--amber` relaxation | Removes local steric clashes without large backbone moves | Always record whether coordinates are `relaxed` or `unrelaxed` |

## Stop / Reject Conditions

- **Reject** sending confidential/unpublished sequences to the public MMseqs2 server when local/offline execution is required.
- **Reject** comparing `rank_001` structures across runs without pinning `--model-type`, `--num-recycle`, `--pair-mode`, template cutoff, and MSA database snapshot.
- **Stop** before treating low-MSA single-sequence predictions or low-`ipTM` (`< 0.6`) multimers as validated experimental interfaces.

## Acceptance Output

Return ColabFold version, MSA provenance (local DB release / precomputed `.a3m` digest / declared public server), `--model-type`, `--num-recycle`, `--pair-mode`, `--amber` status, per-rank `(PDB, scores.json)` table with `(mean_pLDDT, pTM, ipTM)`, and MSA depth check.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/colabfold-prediction-workflow.md)
