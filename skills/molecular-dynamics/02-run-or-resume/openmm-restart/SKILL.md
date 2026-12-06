---
name: openmm-restart
description: "Validate OpenMM checkpoint continuation with explicit system/runtime identity, phase-space and clock checks, short numerical controls and nonduplicated output boundaries."
---

# Validate an OpenMM Continuation

Resume an OpenMM simulation from a binary checkpoint or portable XML `State` while verifying exact `System`/integrator/platform identity, recomputed energy consistency, and nonduplicated output boundaries.

## Decision Procedure & Commands

1. **Choose binary checkpoint vs XML State explicitly:**
   - Binary checkpoint (`saveCheckpoint`/`loadCheckpoint`) preserves internal RNG and integrator state but is **tied to the exact OpenMM version, Platform (`CUDA`/`OpenCL`/`CPU`), precision, and GPU architecture**.
   - XML `State` (`saveState`/`loadState`) is portable across platforms/versions for positions, velocities, periodic box vectors, and parameters, but does **not** preserve internal RNG state.
2. **Verify restored phase space, clock, and recomputed energy separately:**

```python
import openmm as mm
from openmm import app, unit

system = mm.XmlSerializer.deserialize(open("system.xml").read())
integrator = mm.XmlSerializer.deserialize(open("integrator.xml").read())
platform = mm.Platform.getPlatformByName("CUDA")  # bind exact platform & Precision property
sim = app.Simulation(topology, system, integrator, platform, {"Precision": "mixed"})
sim.loadCheckpoint("prod.chk")  # or sim.loadState("prod_state.xml") for portable XML
st = sim.context.getState(getPositions=True, getVelocities=True, getEnergy=True, getParameters=True)
pe_kj = st.getPotentialEnergy().value_in_unit(unit.kilojoules_per_mole)
ke_kj = st.getKineticEnergy().value_in_unit(unit.kilojoules_per_mole)
t_ps = st.getTime().value_in_unit(unit.picoseconds)
```

3. **Run a short deterministic control & negative check when validating a pipeline:** Compare an uninterrupted short run against a save-and-resume run on the same runtime/platform, and confirm that intentionally perturbing a coordinate or system parameter triggers failure. Keep validation probes separate from production exports.
4. **Prevent output boundary corruption:** Bind each output segment (`DCDReporter`/`StateDataReporter`) to its attempt and `[step_start, step_end]` interval; never append without verifying no duplicate boundary frame, gap, or stale scalar line occurs.

## Sanity Ranges & Worked Checks

| Quantity / Check | Typical Acceptance Tolerance | Notes / Pitfalls |
| --- | --- | --- |
| Restored `PotentialEnergy` (same platform/precision) | `|ΔE| <= 0.05 kJ/mol` (`mixed`), `<= 1e-4 kJ/mol` (`double`) | Energy units are **kJ/mol** (`1 kcal/mol = 4.184 kJ/mol`) |
| Restored `Positions` / `Box` | Exact (`0.0 nm` binary; `<= 1e-6 nm` XML) | OpenMM native length unit is **nm** (`1 nm = 10 Å`) |
| Clock (`getTime`, `currentStep`) | Exact match to saved boundary | `loadState` restores `time`; verify `sim.currentStep` explicitly |
| Cross-platform / long-time trajectories | Expect chaotic divergence after ~`10–100 ps` | Divergence at long times is NOT proof of a bad restart |
| Energy sign & finiteness | Finite `pe_kj`, `ke_kj >= 0` | `NaN` or `> 1e6 kJ/mol` indicates topology/coordinate mismatch |

## Stop / Reject Conditions

- **Reject** loading a binary `.chk` across a different OpenMM minor version, Platform, or incompatible GPU architecture—use serialized XML `State` instead and record the RNG discontinuity.
- **Reject** if restored energy disagrees with the saved boundary beyond platform precision tolerance or if `sim.currentStep` was not synchronized before attaching reporters.
- **Stop** before treating a short successful restart or single-frame energy match as equilibration or scientific acceptance.

## Acceptance Output

Return serialized `system.xml`/`integrator.xml` and checkpoint/state digests, OpenMM version, `Platform` and `Precision` properties, restored `(step, time_ps, PE_kJ_mol, KE_kJ_mol)` differences vs boundary, and nonduplicated output segment bounds. See [comparison contract](../../../../references/guide-e5a83502d7fe3793.md) before substituting an alternate implementation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/openmm-restart.md)
