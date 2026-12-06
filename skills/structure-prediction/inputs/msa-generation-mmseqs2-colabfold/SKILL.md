---
name: msa-generation-mmseqs2-colabfold
description: "Generate and audit MMseqs2/ColabFold multiple sequence alignments for AlphaFold3, Boltz-2 and Chai-1 with explicit Neff depth, pairing modes, taxonomy and template-leakage controls."
---

# MSA Generation and Audit (MMseqs2 / ColabFold)

Generate, convert, and audit multiple sequence alignments (`.a3m`) with local `colabfold_search` / `mmseqs` before feeding AlphaFold3, Boltz-2, Chai-1, or ColabFold—checking effective sequence depth (`Neff`), chain pairing, and database/leakage provenance.

## Decision Procedure & Commands

1. **Run MSA search on CPU nodes before requesting GPUs:** Alignment search is CPU/RAM/IO-bound (`10–30+ min` on large local databases) and can trigger HPC GPU-idle timeouts if bundled inside a GPU inference job. Pin exact local database releases (`uniref30`, `colabfold_envdb`, `pdb100`) and avoid sending proprietary sequences to remote servers.
2. **Run local `colabfold_search` and audit `.a3m` query-first identity and `Neff` depth:**

```bash
# CPU-only local MSA generation (never run heavy DB search inside a GPU allocation):
colabfold_search queries.fasta "$COLABFOLD_DB" msa_out/ \
  --threads 16 --db1 uniref30_2302_db --db3 colabfold_envdb_202108_db --use-env 1 --use-templates 0
```

```python
import numpy as np

# Quick A3M integrity + approximate Neff audit (query must be row 0; strip lowercase insertions!):
seqs = []
with open("msa_out/query.a3m") as fh:
    for line in fh:
        line = line.strip()
        if line and not line.startswith(">") and not line.startswith("#"):
            seqs.append("".join(c for c in line if not c.islower()))  # remove insertion columns
L = len(seqs[0])
arr = np.array([list(s) for s in seqs if len(s) == L])
cov = (arr != "-").mean(axis=0)  # per-position non-gap coverage
# Approximate Neff at 80% identity clustering (sample up to 2000 rows for quick triage):
sub = arr[:2000]
sim = (sub[:, None, :] == sub[None, :, :]).mean(axis=-1)
neff = float(np.sum(1.0 / (sim >= 0.80).sum(axis=1)))
print(f"n_seqs={len(arr)}, len={L}, min_pos_cov={cov.min():.2f}, approx_Neff_80={neff:.1f}")
```

3. **Verify multimer pairing mode and downstream dialect:** For heteromers, distinguish **paired MSAs** (same species/taxonomy/operon, capturing inter-chain coevolution) from **unpaired MSAs** (per-chain homologs). Verify exact formatting expected by the target predictor (AF3 JSON `unpairedMsa`/`pairedMsa`, Boltz-2 CSV/A3M `msa:` path, Chai-1 `.aligned.pqt`). For benchmarks, enforce `--template-cutoff` dates strictly prior to target PDB release to prevent template leakage.

## Sanity Ranges & Worked Checks

| Metric / Setting | Typical Healthy Range | Failure / Pitfall |
| --- | --- | --- |
| Row 0 (`query`) identity | Exact match to target construct sequence (no gaps) | Mismatched row 0 silently corrupts residue indexing in AF3/Boltz-2 |
| Effective depth `Neff` (80% id) | `>= 30` adequate; `>= 100` strong coevolution signal | `Neff < 10` ("orphan" protein) causes steep drop in AF2/AF3/Boltz-2 accuracy |
| Per-residue coverage | `>= 50%` across structured domains | Local coverage cliff (`< 10` seqs) produces low-pLDDT loop/domain artifacts |
| Multimer paired depth | `>= 20–50` paired rows for strong interface signal | Artificial/synthetic/viral-host heteromers lack natural paired taxonomy—use `unpaired` carefully |
| Benchmark template cutoff | Strictly `< target_PDB_release_date` | Including post-release homologs leaks the ground-truth fold |

## Stop / Reject Conditions

- **Reject** submitting an `.a3m` whose first sequence does not match the input FASTA/JSON sequence character-for-character (after stripping `\x00` headers).
- **Reject** running heavy local MMseqs2 database scans inside a GPU Slurm job (stage on CPU first and chain GPU inference via `--dependency=afterok`).
- **Stop** before reporting benchmark accuracy gains when homologous templates released after the test structure were not filtered out.

## Acceptance Output

Return `colabfold_search`/`mmseqs` version, local database snapshot names, pairing mode (`unpaired_paired`/`unpaired`/`paired`), `.a3m` digest, `n_seqs`, `approx_Neff_80`, minimum domain coverage, and target predictor handoff check.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/msa-generation-mmseqs2-colabfold.md)
