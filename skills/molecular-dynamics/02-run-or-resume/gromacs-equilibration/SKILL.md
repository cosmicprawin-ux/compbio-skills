---
name: gromacs-equilibration
description: "Build and verify a GROMACS relaxation stage after minimization, including velocity initialization, restraints, coupling, and next-stage checkpoint handoff."
---

# Equilibrate a GROMACS System

Relax a minimized system through explicit NVT and NPT stages with tracked restraints, velocity carriage, ensemble-valid pressure coupling, and verified checkpoint handoff.

## Decision Procedure & Commands

1. **Bind minimized inputs:** Pair minimized coordinates (`em.gro`), exact topology (`topol.top`), and explicit restraint reference (`-r em.gro` whenever `-DPOSRES` is active).
2. **Separate velocity generation from continuation:** Initialize velocities (`gen-vel = yes`, explicit `gen-seed`, `continuation = no`) only in the first dynamics stage (typically NVT). For subsequent stages (e.g., NPT after NVT), set `gen-vel = no`, `continuation = yes`, and pass the prior checkpoint to `grompp -t` (full-precision coordinates/velocities). Preserving thermostat/barostat internal state across identical ensembles also requires passing `-cpi` to `mdrun`.
3. **Run staged NVT -> NPT relaxation and inspect traces:**

```bash
# Stage 1: NVT heating/equilibration with heavy-atom restraints (-r em.gro)
gmx grompp -f nvt.mdp -c em.gro -r em.gro -p topol.top -o nvt.tpr -po mdout_nvt.mdp
gmx mdrun -deffnm nvt -v
# Stage 2: NPT density relaxation carrying full-precision coordinates + velocities via -t nvt.cpt
gmx grompp -f npt.mdp -c nvt.gro -r nvt.gro -t nvt.cpt -p topol.top -o npt.tpr -po mdout_npt.mdp
gmx mdrun -deffnm npt -v
gmx energy -f npt.edr -o npt_check.xvg   # inspect Temperature, Pressure, Density, Box-X/Y/Z
```

4. **Select an ensemble-valid barostat:** In GROMACS 2025/2026, `C-rescale` handles both initial NPT relaxation and production smoothly. `Parrinello-Rahman` can oscillate violently if starting pressure/density is far from equilibrium. Do not use `Berendsen` for production NPT statistics (it suppresses volume fluctuations).

## Sanity Ranges & Worked Checks

| Stage / Observable | Typical Target | Diagnostic / Caution |
| --- | --- | --- |
| Restraint reference (`-r`) | Matches input structure (`em.gro` / `nvt.gro`) | Omitting `-r` with `-DPOSRES` fails `grompp` or uses wrong reference |
| Velocity handoff (`npt.mdp`) | `gen-vel = no`, `continuation = yes`, `grompp -t nvt.cpt` | Regenerating velocities erases NVT thermalization |
| NVT temperature | Converges to `ref-t` within `10–50 ps`, fluctuations `~±2–5 K` | Persistent overshoot signals bad coupling groups or `tau-t` |
| NPT barostat (initial) | `pcoupl = C-rescale`, `tau-p = 2–5 ps`, `compressibility = 4.5e-5 bar^-1` | Switch to `Parrinello-Rahman` only after density plateaus |
| NPT density / box | Water box `~995–1020 kg/m³`, stable `Box-X/Y/Z` plateau | Monotonic drift means NPT is not yet stationary |

## Stop / Reject Conditions

- **Reject** handoff to production if density, box dimensions, or temperature show a clear monotonic trend at the end of NPT.
- **Reject** if `mdrun` reports LINCS warnings, exploding energies, or missing checkpoint/trajectory files.
- **Stop** if a Berendsen-relaxed state is treated as an equilibrated NPT ensemble without a canonical/NPT stage (`C-rescale` or `Parrinello-Rahman`).

## Acceptance Output

Return per-stage `mdout_*.mdp`, parent coordinate/checkpoint/restraint digests, velocity and `continuation` settings, final `(step, time_ps)`, converged `Temperature`/`Density`/`Box` statistics, and verified `npt.gro` + `npt.cpt` handoff paths.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-equilibration.md)
