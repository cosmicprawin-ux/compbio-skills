---
name: trajectory-contact-occupancy
description: "Measure and audit MD residue-residue and protein-ligand contact occupancies with explicit distance cutoffs, periodic minimum-image handling, sequence separation and replica uncertainty."
---

# Trajectory Contact Occupancy Analysis

Compute and compare native/interface residue–residue or protein–ligand contact occupancies with explicit atom-set definitions, PBC minimum-image distances, sequence-separation filters, and multi-replica uncertainty.

## Decision Procedure & Commands

1. **Define exact contact geometry before running:** Specify **(a)** atom set (`heavy atoms`, `CA`, or `CB`), **(b)** distance cutoff (`4.5 Å` heavy-atom standard vs `8.0 Å` `CA`/`CB` contact), **(c)** sequence separation (`|i - j| >= 3` or `>= 4` for intra-chain tertiary contacts to exclude trivial peptide-bond neighbors), and **(d)** periodic minimum-image convention (`box=ts.dimensions`!).
2. **Compute PBC-aware heavy-atom contact occupancy per replica (MDAnalysis):**

```python
import MDAnalysis as mda, numpy as np
from MDAnalysis.analysis import distances

u = mda.Universe("system.tpr", "prod_imaged.xtc")
lig = u.select_atoms("resname LIG and not name H*")
prot_res = u.select_atoms("protein and not name H*").residues
cutoff_A = 4.5  # standard heavy-atom contact cutoff (Å)
counts = np.zeros(len(prot_res), dtype=int)
n_frames = 0

for ts in u.trajectory[burnin::stride]:
    dmat = distances.distance_array(lig.positions, u.select_atoms("protein and not name H*").positions, box=ts.dimensions)
    # Map atom-level min distances cleanly to residue-level binary contact:
    for r_idx, res in enumerate(prot_res):
        r_atoms = res.atoms.select_atoms("not name H*")
        if distances.distance_array(lig.positions, r_atoms.positions, box=ts.dimensions).min() <= cutoff_A:
            counts[r_idx] += 1
    n_frames += 1
occupancy = counts / max(n_frames, 1)  # fraction in [0.0, 1.0]; average across >=3 independent replicas!
```

3. **Report uncertainty across independent replicas (never binomial SE over correlated frames):** Compute occupancy per replica (or decorrelated time blocks) and report `mean ± SEM_replicas`. Test cutoff sensitivity (e.g., `4.0` vs `4.5` vs `5.0 Å`) when claiming a contact "forms" or "breaks" upon mutation or ligand binding.

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical Standard | Pitfall / Confounder |
| --- | --- | --- |
| Heavy-atom contact cutoff | **`4.0–4.5 Å`** (or `3.5 Å` H-bond / salt bridge; `8.0 Å` for `CA`/`CB`) | Comparing `4.5 Å` heavy-atom occupancy against `8.0 Å` `CA` occupancy mixes different definitions |
| Periodic minimum image (`box=`) | Always pass `ts.dimensions` (`PBC` aware) | Omitting `box=` creates false `0%` occupancy whenever a ligand crosses a periodic wall |
| Intra-chain sequence filter | `|res_i - res_j| >= 3` (or `>= 4`) | Including `|i - j| <= 2` floods contact maps with trivial `100%` covalent neighbors |
| Occupancy uncertainty | `SEM` across `>= 3` independent replicas (or block-averaged SE) | Binomial `sqrt(p(1-p)/N_frames)` severely underestimates error on correlated MD frames |
| Persistent vs transient contact | Often `>= 0.7` persistent, `0.3–0.7` moderate, `< 0.1` rare (declare threshold) | A `Δocc = 0.12` difference with replica `SEM = 0.15` is noise, not a real switch |

## Stop / Reject Conditions

- **Reject** contact occupancies computed without PBC minimum-image distances (`box=ts.dimensions`) or verified whole-molecule imaging on multimeric/ligand complexes.
- **Reject** claiming statistically significant contact rewiring from single-replica frame-count binomial/chi-square p-values (`pseudoreplication`).
- **Stop** if residue numbering offsets between WT and mutant (insertions/deletions) were not mapped to a common alignment index before subtracting contact maps.

## Acceptance Output

Return topology/trajectory digests, atom selection (`heavy`/`CA`), distance cutoff (`Å`), PBC box handling, burn-in/stride, sequence-separation filter, per-contact `(mean_occupancy, replica_SEM, cutoff_sensitivity)`, and explicit alignment map for WT-vs-mutant deltas.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-contact-occupancy.md)
