---
name: alchemical-free-energy-setup
description: "Audit alchemical chemical-state and cycle contracts, then distinguish setup defects, missing analysis data and sampling failures before interpreting binding free energies."
---

# Audit an Alchemical Free-Energy Setup

Verify chemical states, thermodynamic cycle legs, atom mappings, soft-core/charge corrections, and state-overlap graph connectivity before running or interpreting ABFE/RBFE binding free energies.

## Decision Procedure & Commands

1. **Freeze thermodynamic cycle, chemical states, and corrections before running MD:** Declare exact quantity (`ΔG_bind` ABFE vs `ΔΔG_bind` RBFE), endpoint direction (`A -> B`), physical legs (`complex`, `solvent`), protonation/tautomer/stereochemistry, atom mapping, force-field/water versions, temperature, and net-charge change (`ΔQ != 0` requires finite-size/co-alchemical ion correction!). For ABFE, include explicit Boresch restraint + standard-state (`1660 Å³`) and symmetry corrections.
2. **Audit overlap-matrix connectivity and inspect cycle closure programmatically:**

```python
import numpy as np
from scipy.sparse.csgraph import connected_components

# Check lambda-window overlap matrix O (K x K) connectivity at declared support threshold (illustrative 0.03):
adj = (O >= 0.03).astype(int)
n_comp, labels = connected_components(adj, directed=False)
min_neighbor_ov = float(np.min(np.diag(O, k=1)))
print(f"connected_components={n_comp}, min_neighbor_overlap={min_neighbor_ov:.4f}")
# Cycle closure check for a closed 3-ligand RBFE triangle (A->B, B->C, C->A):
closure = dG_AB + dG_BC + dG_CA
closure_err = float(np.sqrt(err_AB**2 + err_BC**2 + err_CA**2))
print(f"cycle_closure={closure:+.2f} ± {closure_err:.2f} kcal/mol")
```

3. **Triage defects into four distinct status gates** (`setup blocked`, `analysis incomplete`, `sampling unresolved`, `ready`):

| Observation | Status & Decision | Verification Before Upgrading |
| --- | --- | --- |
| Wrong molecule/charge, nonfinite schedule, mismatched units/Hamiltonians | **setup blocked** — stop estimation and fix input topology/mapping | Reopen resolved lambda inputs; verify soft-core, decoupling copies, and negative control |
| Missing foreign-state energies or sampled windows after burn-in | **analysis incomplete** — mark support unknown (never zero-fill!) | Inventory `N_k` by leg/state/repeat; restore data or switch to valid TI contract |
| Path disconnects (`n_comp > 1`) after burn-in despite all-data overlap | **sampling unresolved** — withhold end-to-end `ΔG` | Diagnose failing intervals; add equilibrated intermediate windows and re-check |
| Forward/reverse curves, independent starts, or cycle closure disagree | **sampling unresolved** — diagnose conformational/hydration barrier | Separate solvent vs complex legs; inspect buried waters and alternative starting poses |
| Small BAR/MBAR SE on stable-looking curve | Conditional precision ONLY (not unseen-basin coverage) | Report decorrelation/block SE, repeat variance, and independent starting poses |
| Experimental comparison requested | Separate ranking (`ρ`/`τ`) from magnitude (`RMSE`/`MUE`) | Match assay mechanism/conditions; disclose any fitted experimental offset separately |

## Stop / Reject Conditions

- **Reject** interpreting a binding free energy when a charge-changing perturbation (`ΔQ != 0`) lacks a validated net-charge correction or when an ABFE cycle omits standard-state/restraint corrections.
- **Reject** fabricating or zero-filling missing foreign-state energies in `u_kn`, or promoting graph connectivity alone as proof of thermodynamic convergence.
- **Stop** before treating closed-cycle agreement (`|closure| < 1 kcal/mol`) as proof of force-field accuracy (cycle closure detects sampling/hysteresis error, not systematic Hamiltonian bias).

## Acceptance Output

Return chemical-state/mapping digests, cycle legs and corrections (`ΔQ`, Boresch/standard-state), status label (`setup blocked` / `analysis incomplete` / `sampling unresolved` / `ready`), `n_comp` and `min_neighbor_overlap`, cycle-closure receipts, and decision-limiting uncertainties. See [decision evidence and limits](../../../../references/guide-46a7748693002482.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/alchemical-free-energy-setup.md)
