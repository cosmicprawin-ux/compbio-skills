---
name: structure-superposition
description: "Superpose protein structures with explicit atom/residue correspondence, Kabsch/TM-align/USalign conventions, length-normalization rules and separate global vs local pocket RMSD."
---

# Structural Superposition and Fold Comparison

Align protein structures cleanly with verified residue correspondence, explicit normalization (`TM-score` vs `RMSD` vs `lDDT`), and strict separation between global backbone fit and local binding-site displacement.

## Decision Procedure & Commands

1. **Choose alignment algorithm to match the scientific question:**
   - **Matched sequence / identical construct (`Kabsch` / BioPython / Gemmi / MDAnalysis):** Aligns exact paired `CA` or backbone (`N, CA, C, O`) atoms—requires explicit sequence/residue map (never blindly zip unequal-length chains!).
   - **Homologs, insertions/deletions, or multidomain folds (`USalign` / `TM-align`):** Finds sequence-independent optimal 3D correspondence and reports length-normalized `TM-score` (`0–1`), `RMSD` (`Å`), and aligned residue count (`L_ali`).
   - **Superposition-free local accuracy (`lDDT` / OpenStructure):** Evaluates local inter-atomic distance preservation without global rigid-body sensitivity to hinge motions.
2. **Run `USalign` (or matched-residue Kabsch alignment) and report full alignment scope:**

```bash
# Universal structural alignment (monomer or multimer via -mm 1); reports TM1 (norm by model1), TM2 (norm by model2), RMSD:
USalign mobile.cif ref.cif -outfmt 2 -o superposed_mobile
```

```python
import numpy as np

# Exact Kabsch rigid-body superposition on matched (N, 3) coordinate arrays P (mobile) -> Q (reference):
def kabsch_rmsd(P: np.ndarray, Q: np.ndarray) -> float:
    assert P.shape == Q.shape and P.ndim == 2 and P.shape[1] == 3
    Pc, Qc = P - P.mean(axis=0), Q - Q.mean(axis=0)
    U, _, Vt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(Vt.T @ U.T))  # enforce proper rotation det(R) = +1 (NO mirror reflection!)
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    diff = (Pc @ R.T) - Qc
    return float(np.sqrt(np.mean(np.sum(diff ** 2, axis=1))))
```

3. **Separate global fit from local pocket RMSD:** For apo/holo or hinge-motion comparisons, report **(a)** global `CA` RMSD (noting excluded flexible loops/tails), **(b)** per-domain RMSD, and **(c)** binding-pocket heavy-atom RMSD computed *both* under the global transform and under a pocket-local fit.

## Sanity Ranges & Worked Checks

| Metric | Interpretation Band | Critical Pitfall |
| --- | --- | --- |
| `TM-score` (`0–1`) | `< 0.3` random; `>= 0.5` same fold superfamily; `>= 0.8` high structural similarity | Always state WHICH chain length normalizes `TM-score` (`TM1` vs `TM2`) on unequal lengths! |
| Global `CA` `RMSD` (`Å`) | `< 1.0 Å` near-identical; `1–2 Å` close; `> 3 Å` conformational shift or poor model | `RMSD` scales with protein length and explodes from a single floppy loop or domain hinge |
| Proper rotation (`det(R) = +1`) | Strictly `+1` (no mirror reflection!) | Forgetting the `det` sign check in SVD Kabsch can invert D/L chirality on symmetric inputs |
| Sequence / residue coverage | Always report `L_aligned / L_ref` alongside `RMSD` | A `0.8 Å` RMSD over only 30% of residues hides unaligned/misfolded domains |
| Multimer chain permutation | Use `USalign -mm 1` (optimal chain assignment) | Fixed chain-ID pairing (`A->A, B->B`) fails when homomer chains are swapped (`A->B, B->A`) |

## Stop / Reject Conditions

- **Reject** reporting `RMSD` or `TM-score` without stating the exact atom selection (`CA`/`backbone`/`all-heavy`), aligned residue count (`L_aligned`), and normalization chain length.
- **Reject** claiming two multidomain structures have "different folds" from high global `RMSD` without testing per-domain superposition or `lDDT` (hinge rotation inflates global `RMSD`).
- **Stop** if a custom Kabsch script omits the `det(R) == +1` chirality guard or blindly pairs residues by raw index across gapped chains.

## Acceptance Output

Return mobile/reference structure digests, algorithm/version (`USalign`/`Kabsch`), chain/residue mapping and omitted residues, `L_aligned / L_mobile / L_ref`, `(TM1, TM2, RMSD_Å, local_pocket_RMSD_Å)`, and proper-rotation check.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/structure-superposition.md)
