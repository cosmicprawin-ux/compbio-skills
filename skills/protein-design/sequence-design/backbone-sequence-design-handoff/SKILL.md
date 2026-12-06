---
name: backbone-sequence-design-handoff
description: "Audit the full de novo protein design handoff from generated backbone through inverse folding and independent refolding with immutable design IDs, motif checks and scRMSD/pLDDT filters."
---

# Backbone-to-Sequence-to-Refold Protein Design Handoff

Enforce immutable design lineage, fixed-motif residue verification, and independent refolding/self-consistency filtering (`scRMSD`, `motif_RMSD`, `pLDDT`, `PAE`) across the backbone -> inverse-folding -> structure-prediction pipeline.

## Decision Procedure & Commands

1. **Preserve immutable design IDs across every stage:** Track every candidate through `backbone_id -> sequence_id -> refold_id` with exact SHA-256 digests, fixed-motif maps (`.trb` `con_ref_pdb_idx -> con_hal_pdb_idx`), and chemical context (ligands/cofactors/target chain). Never silently renumber residues across tools without recording the index map.
2. **Audit sequence designability with independent refolding (`ESMFold`/`AF2`/`AF3`) and explicit geometric filters:**

```python
import numpy as np, pandas as pd

# Aggregate design-stage metrics into one auditable candidate triage table (never filter on MPNN score alone!):
# Columns: design_id, backbone_id, mpnn_score, refold_plddt, refold_pae_inter, sc_rmsd_A, motif_rmsd_A, clashscore
df = pd.read_csv("design_handoff_metrics.csv")
passed = df[
    (df["sc_rmsd_A"] <= 2.0) &          # self-consistency backbone CA RMSD (designed vs refolded)
    (df["motif_rmsd_A"] <= 1.0) &       # functional motif heavy-atom / backbone preservation
    (df["refold_plddt"] >= 80.0) &      # refold confidence (strictly >=80-85 for de novo scaffolds)
    (df["refold_pae_inter"] <= 10.0)    # interface PAE for binders (drop filter for monomers)
].sort_values(["sc_rmsd_A", "refold_pae_inter"])
print(f"Designability pass rate: {len(passed)}/{len(df)} ({100*len(passed)/max(len(df),1):.1f}%)")
```

3. **Keep in-silico designability distinct from experimental expression and binding:** Passing `scRMSD < 2 Å` and `pLDDT > 85` establishes **in-silico fold consistency**, NOT experimental solubility, thermostability, binding affinity (`Kd`), or catalytic activity. Also check sequence diversity (`MMseqs2` clustering) and unwanted homodimerization/hydrophobic surface patches before ordering genes.

## Sanity Ranges & Worked Checks

| Filtering Metric | Common In-Silico Pass Gate | Pitfall / Failure Mode |
| --- | --- | --- |
| `scRMSD` (backbone `CA`, design vs refold) | **`<= 2.0 Å`** (`<= 1.5 Å` high stringency) | Passing MPNN sequences without refolding misses unfolded/misfolded designs |
| `motif_RMSD` (fixed catalytic/epitope motif) | **`<= 1.0 Å`** (backbone) / `<= 1.5 Å` (all-atom catalytic) | Global `scRMSD < 2 Å` can still hide a displaced active-site triad |
| Refold `pLDDT` / `pAE_interaction` | `pLDDT >= 80–85`; binder `iPAE <= 10 Å`, `ipTM >= 0.8` | Single-sequence AF2 vs MSA-based AF2 yield different `pLDDT` scales—keep fixed! |
| Fixed-residue audit | `100%` exact amino-acid match at every constrained motif site | Off-by-one indexing between `.trb` and MPNN silently mutates catalytic residues |
| Sequence complexity / aggregation | Check hydrophobic surface patches, unpaired `CYS`, low-complexity repeats | High-MPNN-likelihood designs can still aggregate or fail E. coli expression |

## Stop / Reject Conditions

- **Reject** advancing designs to experimental ordering based solely on ProteinMPNN/LigandMPNN log-likelihood without independent refolding (`scRMSD`, `pLDDT`, `motif_RMSD`) and clash checks.
- **Reject** any candidate where fixed motif/hotspot residues mutated between the `.trb` backbone map and final FASTA sequence.
- **Stop** if the same predictor weights that generated the backbone are used as the sole "independent" refolding oracle (use an orthogonal refolding model).

## Acceptance Output

Return immutable lineage table (`backbone_id -> sequence_id -> refold_id`), fixed-motif identity verification (`100%` pass), pinned tool versions/checkpoints, designability funnel (`n_backbones -> n_sequences -> n_refold_pass`), diversity clusters, and explicit experimental-validation caveats.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/backbone-sequence-design-handoff.md)
