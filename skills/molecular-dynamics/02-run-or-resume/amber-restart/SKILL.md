---
name: amber-restart
description: "Audit a periodic Amber NetCDF restart against its exact producing topology and log, then verify a short PMEMD continuation. Use for mismatched or wrong-engine inputs, restart clock checks, and CPU smoke tests."
---

# Periodic Amber NetCDF Restart Procedure

Verify that an Amber NetCDF restart (`.ncrst`/`.rst7`) matches its producing topology (`.prmtop`) and output log (`.out`), then execute and audit a clean `pmemd` continuation.

## Decision Procedure & Commands

1. **Bind manifest & reject wrong-engine files:** Record digests for `.prmtop`, `.ncrst`, producing `.out`, and `.in` deck. Atom count alone does not prove topology match; reject GROMACS (`.cpt`/`.tpr`) or NAMD (`.coor`/`.vel`) files routed here.
2. **Inspect NetCDF header, units, box, and saved clock:** Amber NetCDF restarts store velocities with a `scale_factor` attribute converting internal time units (`1 / 20.455 ps`) to `Å/ps`—check whether your reader already applies `scale_factor` so it is never applied twice.

```python
import numpy as np
from scipy.io import netcdf_file  # or netCDF4.Dataset (auto-applies scale_factor!)

with netcdf_file("prod1.ncrst", "r", mmap=False) as nc:
    conv = getattr(nc, "Conventions", b"").decode() if isinstance(getattr(nc, "Conventions", ""), bytes) else getattr(nc, "Conventions", "")
    t_ps = float(nc.variables["time"].getValue())
    coords = nc.variables["coordinates"][:]
    vels = nc.variables["velocities"][:]
    vel_scale = getattr(nc.variables["velocities"], "scale_factor", 1.0)
    cell = nc.variables["cell_lengths"][:]
    assert "AMBERRESTART" in conv and np.all(np.isfinite(coords)) and np.all(np.isfinite(vels)) and np.all(cell > 0)
```

3. **Run continuation in a fresh directory** with identical physical settings (`irest=1, ntx=5`, `ig=-1` for Langevin `ntt=3`), enough `nstlim` steps to cover thermostat/barostat intervals, and distinct output filenames:

```bash
pmemd.cuda -O -i prod_cont.in -o prod2.out -p system.prmtop \
  -c prod1.ncrst -r prod2.ncrst -x prod2.nc -inf prod2.mdinfo
```

4. **Verify clock continuity:** Independently read `prod2.out` and `prod2.ncrst` to confirm `TIME(PS)` starts at `prod1.ncrst`'s saved time and advances by `nstlim * dt`. Distinguish segment-relative `NSTEP` from cumulative physical `TIME(PS)`.

## Sanity Ranges & Worked Checks

| Check | Expected Value / Contract | Failure Signal |
| --- | --- | --- |
| NetCDF convention | `AMBERRESTART` with `coordinates`, `velocities`, `cell_lengths`, `cell_angles`, `time` | Missing `velocities` -> cannot use `irest=1, ntx=5` |
| Restart flags (`mdin`) | `irest=1, ntx=5` (periodic continuation with velocities) | `irest=0, ntx=1` silently discards velocities and resets clock |
| Clock match vs log | `|t_ncrst - t_log_final| <= 1e-3 ps` | Large gap indicates mismatched log or truncated write |
| Velocity `scale_factor` | `20.455` (`netCDF4` applies automatically; `scipy.io.netcdf_file` does NOT) | Double-scaling gives `~418x` wrong kinetic energy |
| Final time arithmetic | `t_end == t_start + nstlim * dt` (e.g., `1000.0 + 50000*0.002 = 1100.0 ps`) | Segment `NSTEP` resets to `nstlim`; always check `TIME(PS)` |

## Stop / Reject Conditions

- **Reject** if `prod1.ncrst` lacks `velocities`, has nonfinite coordinates/velocities, or has zero/non-positive periodic `cell_lengths`.
- **Reject** if `t_ncrst` disagrees with producing `.out` beyond declared precision tolerance (preserve failed preflight).
- **Stop** if input is nonperiodic, ASCII `.rst7`, replica-exchange, or enhanced sampling—apply the corresponding specialized state check rather than forcing this periodic NetCDF contract.

## Acceptance Output

Return input/output digests, `AMBERRESTART` atom/cell/velocity audit, `irest=1, ntx=5` settings, verified `TIME(PS)` continuity (`t_start -> t_end`), and explicit distinction between input audit vs executed continuation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-restart.md)
