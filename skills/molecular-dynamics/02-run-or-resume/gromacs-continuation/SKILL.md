---
name: gromacs-continuation
description: "Check whether a GROMACS checkpoint belongs to the producing TPR and whether its original outputs can be appended. Use for local GROMACS restart, length-only extensions, missing or mismatched checkpoints, conflicting append files, and Amber or NAMD files supplied as GROMACS inputs."
---

# GROMACS Checkpoint Continuation

Verify that a `.cpt` checkpoint belongs to its producing `.tpr` and resume or extend the trajectory without silent fresh starts or corrupt output concatenation.

## Decision Procedure & Commands

1. **Bind inputs:** Record paths and SHA-256 digests for the producing `.tpr`, `.cpt`, and original output files (`md.log`, `md.xtc`, `md.edr`). Amber (`.prmtop`/`.ncrst`) and NAMD (`.psf`/`.coor`) artifacts belong to different engine procedures.
2. **Inspect checkpoint identity and clock** before launching `mdrun` (an absent `-cpi` silently starts from step 0):

```bash
gmx check -f state.cpt                    # read saved step, time (ps), and stored output filenames
gmx dump -cp state.cpt | head -n 40       # verify checkpoint precision, offsets, and checksums
# Length-only extension (adds time in ps; keep original .tpr untouched):
gmx convert-tpr -s prod.tpr -extend 10000 -o prod_ext.tpr
# Safe continuation into a new numbered part (preferred when original files must remain immutable):
gmx mdrun -s prod_ext.tpr -cpi state.cpt -noappend -deffnm prod
# Append continuation (only in a working directory holding the complete unmodified original output set):
gmx mdrun -s prod_ext.tpr -cpi state.cpt -append -deffnm prod
```

3. **Choose `-noappend` vs `-append` explicitly:** For `-append`, copy the complete original output set to a fresh working directory and preserve checkpoint-recorded filenames, byte offsets, and checksums. Do not rename or delete files to bypass GROMACS checksum protection.
4. **Verify resumed outputs:** Read the starting and final step/time from `md.log` and the new `.cpt`; for `-append`, confirm the original byte prefix up to each checkpoint offset is unchanged.

## Sanity Ranges & Worked Checks

| Check | Expected / Acceptable | Flag or Action |
| --- | --- | --- |
| Checkpoint existence | `.cpt` readable before launch | Never rely on optional `-cpi`; require file presence |
| Extension unit (`-extend`) | Picoseconds (`10000` = `10 ns`) | Verify `t_target = t_cpt + extend` in `gmx dump` |
| Start step continuity | `step_start == step_cpt`, `t_start == t_cpt` | `step_start == 0` indicates silent fresh restart |
| Time delta (`dt * nsteps`) | `t_end - t_start == nsteps * dt` (e.g., `0.002 ps * 500000 = 1000 ps`) | Mismatch indicates early stop or wrong `.tpr` |
| Append checksum check | Exact match on all files listed in `.cpt` | Switch to `-noappend` if original outputs are partial |

## Stop / Reject Conditions

- **Reject** if `-cpi` file is missing, unreadable, or fails `gmx check` (prevents accidental step-0 overwrite).
- **Reject** length-only continuation if thermostat, barostat, force field, or restraints changed (requires a new `grompp` stage review).
- **Reject** `-append` if any checkpoint-named output file is truncated, missing, or edited; never bypass checksum errors by deleting files.
- **Stop** if `mdrun` exits 0 without advancing past `step_cpt` (process completion alone does not prove continuation).

## Acceptance Output

Return producing `.tpr`/`.cpt` digests, exact `gmx` version/command, `-append` vs `-noappend` mode, verified `(step_start, t_start_ps) -> (step_end, t_end_ps)`, log warning check (LINCS/SHAKE/fatal), and any omitted checks.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-continuation.md)
