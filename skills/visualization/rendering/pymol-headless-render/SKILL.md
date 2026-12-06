---
name: pymol-headless-render
description: "Render a local molecular structure to a checked PNG with open-source PyMOL in command-line mode."
---

# Render a Molecular Structure with Headless PyMOL CLI

Produce deterministic, publication-grade molecular figures in headless batch mode (`pymol -ckq`) with pinned camera views, explicit coordinate-state selection, and programmatic PNG verification.

## Decision Procedure & Commands

1. **Bind input structure, model state, and selections explicitly:** Verify source PDB/mmCIF digest, target chains/ligands/residues, and coordinate state (`orient` defaults to all states; pass `state=-1` for the current state or an explicit `state=1` for NMR/MD ensembles).
2. **Write a deterministic `.pml` script with pinned camera matrix and ray dimensions** (run with `-c` headless, `-k` ignore user `pymolrc`/plugins, `-q` quiet startup):

```pml
# render.pml — deterministic open-source PyMOL headless scene
reinitialize
load structure.cif, target
hide everything
show cartoon, target and polymer.protein
show sticks, target and organic
color marine, target and polymer.protein
color orange, target and organic and elem C
bg_color white
set ray_opaque_background, 1
set antialias, 2
orient target, state=1
# Paste exact get_view() matrix here when comparing multiple structures in one frame:
ray 1600, 1200
png render_out.png, dpi=300
quit
```

```bash
pymol -ckq render.pml > pymol_render.log 2>&1
python3 -c 'from PIL import Image; import numpy as np
im = Image.open("render_out.png"); arr = np.asarray(im)
print("size:", im.size, "mode:", im.mode, "non_white_frac:", float((arr[..., :3] < 250).any(-1).mean()))'
```

3. **Verify image dimensions, non-blank foreground, and selection fidelity:** Confirm exit code `0`, zero `Error:` lines in `pymol_render.log`, exact pixel dimensions (`1600x1200`), non-trivial visible foreground (`non_white_frac > 0.01`), and visual/semantic verification of intended chains/ligands.

## Sanity Ranges & Worked Checks

| Parameter / Check | Typical Publication Setting | Pitfall / Failure Signal |
| --- | --- | --- |
| CLI flags | `pymol -ckq script.pml` | Missing `-k` loads user `~/.pymolrc` and breaks reproducibility |
| Resolution & DPI | `1600x1200` to `2400x1800` px, `dpi=300`, `antialias=2` | Omitting `ray W, H` renders low-res OpenGL viewport or blank image headless |
| Background | `bg_color white` + `set ray_opaque_background, 1` (or `0` for transparent) | Transparent background renders black in viewers without alpha support |
| Multi-state `orient` | Explicit `state=1` (or `state=-1` current) | Default `orient` spans all states and shifts zoom across ensembles |
| Foreground check | `non_white_frac` in `[0.02, 0.90]` | `0.00` = empty selection, clipped camera, or wrong chain ID! |

## Stop / Reject Conditions

- **Reject** calling a render successful solely from `pymol` exit code `0` without decoding the PNG, checking exact dimensions, and confirming non-blank visible foreground.
- **Reject** comparing side-by-side structural figures (e.g., WT vs mutant or apo vs holo) without aligning coordinates first and pinning an identical `set_view(...)` camera matrix.
- **Stop** if headless rendering falls back to an incompatible GUI/OpenGL backend on a compute node—verify open-source PyMOL software ray tracer (`ray`) works with `-ckq`.

## Acceptance Output

Return source PDB/mmCIF digest, open-source PyMOL version, exact `.pml` script digest, command (`pymol -ckq`), PNG dimensions/mode/non-blank fraction, log error check, and explicit visual-content verification note.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pymol-headless-render.md)
