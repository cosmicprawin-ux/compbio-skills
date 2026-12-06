---
name: openmm-minimization-equilibration
description: "Run and verify OpenMM energy minimization plus staged NVT and NPT equilibration with LangevinMiddleIntegrator, position restraints, MonteCarloBarostat and thermodynamic sanity checks."
---

# OpenMM Minimization and Staged NVT/NPT Equilibration

Relax a prepared OpenMM `System` through bounded energy minimization, restrained NVT heating, and NPT density equilibration with verified potential-energy drop, temperature, and volume stationarity.

## Decision Procedure & Commands

1. **Separate minimization from dynamics:** Minimize with `sim.minimizeEnergy(tolerance=10*unit.kilojoule_per_mole/unit.nanometer, maxIterations=...)` and log pre- vs post-minimization potential energy (`kJ/mol`). A finite negative energy drop confirms clash relief, NOT conformational equilibration.
2. **Apply harmonic heavy-atom position restraints during NVT and initial NPT:** Use `CustomExternalForce("0.5*k*periodicdistance(x,y,z,x0,y0,z0)^2")` so restraints respect periodic boundaries cleanly, then gradually release `k` (`1000 -> 100 -> 0 kJ/(mol·nm²)`).
3. **Use `LangevinMiddleIntegrator` and add `MonteCarloBarostat` only for NPT:**

```python
import openmm as mm
from openmm import app, unit

system = mm.XmlSerializer.deserialize(open("system.xml").read())
pdb = app.PDBFile("prepared.pdb")
# Add periodic-safe heavy-atom restraints (update global param 'k' via sim.context.setParameter)
restraint = mm.CustomExternalForce("0.5*k*periodicdistance(x,y,z,x0,y0,z0)^2")
restraint.addGlobalParameter("k", 1000.0)  # kJ/(mol*nm^2)
for p in ("x0", "y0", "z0"): restraint.addPerParticleParameter(p)
for atom in pdb.topology.atoms():
    if atom.residue.name not in ("HOH", "NA", "CL") and atom.element.symbol != "H":
        restraint.addParticle(atom.index, pdb.positions[atom.index].value_in_unit(unit.nanometer))
system.addForce(restraint)

integrator = mm.LangevinMiddleIntegrator(300*unit.kelvin, 1.0/unit.picosecond, 0.002*unit.picosecond)
sim = app.Simulation(pdb.topology, system, integrator)
sim.context.setPositions(pdb.positions)
e0 = sim.context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoules_per_mole)
sim.minimizeEnergy(maxIterations=1000)
e1 = sim.context.getState(getEnergy=True).getPotentialEnergy().value_in_unit(unit.kilojoules_per_mole)
sim.context.setVelocitiesToTemperature(300*unit.kelvin)
sim.step(50000)  # 100 ps NVT
system.addForce(mm.MonteCarloBarostat(1.0*unit.bar, 300*unit.kelvin, 25))
sim.context.reinitialize(preserveState=True)
sim.step(100000)  # 200 ps NPT; saveState("npt_state.xml") for production handoff
```

4. **Check thermodynamic convergence before production:** Verify finite energy drop (`e1 < e0`), temperature stability around target `T`, and stabilized box volume/density before removing restraints and handing off `npt_state.xml`.

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical All-Atom Range | Diagnostic / Failure Signal |
| --- | --- | --- |
| Minimization `E_after - E_before` | Strictly negative (`E_after < E_before`), finite `kJ/mol` | Positive/NaN energy indicates overlapping atoms or broken topology |
| `LangevinMiddleIntegrator` | `dt = 0.002 ps` (`2 fs`), friction `1.0 ps^-1` | `dt > 0.002 ps` without HMR (`hydrogenMass`) risks SHAKE/SETTLE failure |
| Position restraint `k` | `1000 -> 100 -> 0 kJ/(mol·nm²)` staged release | Abruptly zeroing `k` before density stabilizes can distort solute |
| `MonteCarloBarostat` | `1.0 bar`, `T_ref`, `frequency = 25` steps | Remember `sim.context.reinitialize(preserveState=True)` after `addForce` |
| Water density / temperature | `~0.995–1.020 g/mL`; `T` within `±3–5 K` of `T_ref` | Monotonic volume/density drift means NPT is unfinished |

## Stop / Reject Conditions

- **Reject** calling `system.addForce(MonteCarloBarostat(...))` after `Simulation` creation without calling `sim.context.reinitialize(preserveState=True)` (otherwise the barostat is silently inactive!).
- **Reject** proceeding to production with `NaN` energies, unrelaxed box-volume drift, or active `k > 0` position restraints left enabled unintentionally.
- **Stop** before interpreting a 100-iteration CPU minimization or short NVT/NPT relaxation as an equilibrated biological ensemble.

## Acceptance Output

Return `e0 -> e1` minimization energy (`kJ/mol`), integrator/barostat settings, restraint schedule, platform/precision (`CPU`/`CUDA`/`OpenCL`), NVT/NPT temperature & density summaries, and verified `npt_state.xml` + `integrator.xml` digests.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/openmm-minimization-equilibration.md)
