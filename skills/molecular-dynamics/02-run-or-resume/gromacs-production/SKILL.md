---
name: gromacs-production
description: "Prepare and review a GROMACS production TPR, launch profile, and trajectory, energy and checkpoint outputs from a compatible equilibrated state."
---

# Prepare and Review GROMACS Production Dynamics

Build and audit a production `.tpr` from a verified equilibrated state with an ensemble-correct thermostat/barostat, explicit output cadence, and verified trajectory/energy integrity.

## Decision Procedure & Commands

1. **Bind parent handoff:** Match equilibrated coordinates (`.gro`), checkpoint (`.cpt`), topology (`.top`), and all local `.itp` includes. Freeze the production `.mdp`, target ensemble, timestep, duration, and output stride; distinguish a new independent replica (`gen-vel = yes`, unique seed) from a continued trajectory (`-t npt.cpt`, `gen-vel = no`).
2. **Verify ensemble-valid coupling:** In GROMACS 2025/2026, avoid Berendsen temperature or pressure coupling for production (Berendsen does not sample the canonical/NPT ensemble). Use `v-rescale` for temperature and `C-rescale` or `Parrinello-Rahman` for NPT pressure.
3. **Assemble `.tpr` and inspect effective settings:**

```bash
gmx grompp -f prod.mdp -c npt.gro -t npt.cpt -p topol.top -o prod.tpr -po mdout_prod.mdp
gmx check -s1 npt.tpr -s2 prod.tpr       # confirm only intended MDP changes (e.g., restraints off)
gmx mdrun -deffnm prod -cpi prod.cpt -noappend -v
gmx energy -f prod.edr -o prod_energy.xvg << 'EOF'
Potential
Temperature
Pressure
Density
EOF
```

4. **Check version-sensitive GPU/PME caveats (through 2026-11-29):** Record exact `gmx --version` and CPU/GPU/PME offload flags. [GROMACS 2026.4 release notes](https://manual.gromacs.org/documentation/2026.4/release-notes/2026/2026.4.html) fix experimental GPU nonbonded free-energy forces (`sc-power=2`), stale shift vectors under GPU domain decomposition with changing cells, and missing PME contributions in selected force outputs—check applicability before reusing affected builds.

## Sanity Ranges & Worked Checks

| Parameter / Observable | Typical All-Atom Range | Interpretation / Caution |
| --- | --- | --- |
| Timestep `dt` | `0.002 ps` (`2 fs`, `constraints = h-bonds`) | `0.004 ps` requires HMR (`mass-repartition-factor`); never without validation |
| Thermostat | `v-rescale`, `tau-t = 0.1–1.0 ps` | Avoid `berendsen` for production statistics |
| Barostat (NPT) | `C-rescale` (`tau-p = 2–5 ps`) or `Parrinello-Rahman` (`tau-p = 2–5 ps`) | Avoid `berendsen` barostat (wrong volume fluctuations) |
| Potential energy (`Potential`) | Finite, no sudden spikes or monotonic drift | `NaN`/infinite or blow-up indicates bad contacts or unstable `dt` |
| Temperature / Density | Within ~`±2–5 K` of `ref-t`; water density `~995–1020 kg/m³` | Systematic drift signals coupling or barostat failure |
| Elapsed physical time | `nsteps * dt` (report physical time separate from local step resets) | Short launch smoke (e.g., <1 ns) never proves sampling convergence |

## Stop / Reject Conditions

- **Reject** if `prod.mdp` retains equilibration position restraints (`define = -DPOSRES`) unintentionally, or uses Berendsen barostat for NPT ensemble statistics without historical-replication justification.
- **Reject** if `md.log` contains unresolved LINCS warnings, domain-decomposition crashes, or nonfinite energies.
- **Stop** before claiming equilibrated sampling from a short run or single replica; evaluate stationarity and replica uncertainty separately.

## Acceptance Output

Return parent checkpoint/topology digests, `mdout_prod.mdp`, exact `gmx` version/offload mode, final `(step, time_ps)`, finite energy summary (`Potential`, `Temperature`, `Pressure`, `Density`), warning audit, and trajectory frame count/stride.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-production.md)
