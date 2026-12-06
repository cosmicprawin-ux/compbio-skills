---
name: openmm-production
description: "Configure and audit OpenMM production MD with CheckpointReporter, StateDataReporter, DCD/XTC trajectory export, CPU vs CUDA/OpenCL platform validation and energy/drift verification."
---

# Configure and Audit OpenMM Production MD

Execute OpenMM production simulations with explicit Platform/Precision binding, dual binary+XML checkpointing, non-overlapping trajectory reporters, and verified energy/timing integrity.

## Decision Procedure & Commands

1. **Verify target Platform and Precision explicitly:** Never assume OpenMM silently picked CUDA—query `mm.Platform.getPlatform(i).getName()` and explicitly bind `CUDA` (with `{"Precision": "mixed"}`) or `CPU`, logging exact OpenMM version and device properties. CPU acceptance does NOT qualify GPU runs.
2. **Load equilibrated state, zero restraints, and attach structured reporters:** Use `StateDataReporter` (CSV/TSV with step, time, PE, KE, T, density, speed), `XTCReporter`/`DCDReporter` (with `enforcePeriodicBox=True`), and both `CheckpointReporter` (same-platform fast resume) and periodic `saveState()` XML snapshots (portable).

```python
import openmm as mm
from openmm import app, unit

system = mm.XmlSerializer.deserialize(open("prod_system.xml").read())  # restraints removed; barostat included
integrator = mm.LangevinMiddleIntegrator(300*unit.kelvin, 1.0/unit.picosecond, 0.002*unit.picosecond)
platform = mm.Platform.getPlatformByName("CUDA")
sim = app.Simulation(pdb.topology, system, integrator, platform, {"Precision": "mixed"})
sim.loadState("npt_state.xml")
sim.currentStep = 0  # explicit production origin (or keep continuous step counter and document)

sim.reporters.append(app.StateDataReporter("prod_state.csv", 5000, step=True, time=True,
                     potentialEnergy=True, kineticEnergy=True, temperature=True, density=True, speed=True))
sim.reporters.append(app.DCDReporter("prod.dcd", 5000, enforcePeriodicBox=True))
sim.reporters.append(app.CheckpointReporter("prod.chk", 50000))
sim.step(5_000_000)  # 10 ns at 2 fs/step
sim.saveState("prod_final_state.xml")
```

3. **Audit production outputs independently:** Verify finite potential/kinetic energies across every logged row, confirm frame count matches `nsteps // reportInterval`, inspect temperature/density stationarity, and verify `prod_final_state.xml` reloads cleanly (see [openmm-restart](../openmm-restart/SKILL.md)).

## Sanity Ranges & Worked Checks

| Metric / Setting | Typical Production Target | Pitfall / Red Flag |
| --- | --- | --- |
| Platform & `Precision` | `CUDA` + `mixed` (default GPU); `double` for energy/gradient audits | Silent fallback to `Reference` or `CPU` slows runs 100–1000x |
| Trajectory stride | `5000` steps (`10 ps` at `2 fs`) -> `1000` frames per `10 ns` | Too frequent (`<100` steps) creates multi-GB I/O bottlenecks |
| `enforcePeriodicBox` | `True` (keeps molecules whole in primary box) | `False` lets coordinates diffuse arbitrarily far over long runs |
| Potential energy & `T` | Finite everywhere, stable mean/SD, no spikes | `NaN` or `Particle coordinate is NaN` -> bad step/clash/barostat |
| Throughput (`ns/day`) | Explicit platform- and system-size-dependent value | Compare wall time only under matched hardware, precision, and cutoff |

## Stop / Reject Conditions

- **Reject** claiming GPU execution without verifying `sim.context.getPlatform().getName()` (`CUDA`/`OpenCL`) and active GPU compute telemetry.
- **Reject** trajectories with `NaN` rows in `StateDataReporter`, missing final checkpoint/XML state, or unverified frame-count mismatch against `nsteps`.
- **Stop** before reusing a binary `.chk` file across different OpenMM versions or GPU architectures—use `prod_final_state.xml` (`saveState`/`loadState`) instead.

## Acceptance Output

Return OpenMM version, `Platform` and `Precision`, `prod_system.xml` + `npt_state.xml` digests, exact `nsteps`/`dt`/stride, verified frame count, finite PE/KE/T/density summary statistics, throughput (`ns/day`), and final `prod.chk` + `prod_final_state.xml` digests.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/openmm-production.md)
