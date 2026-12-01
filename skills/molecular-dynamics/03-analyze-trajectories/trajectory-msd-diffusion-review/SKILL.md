---
name: trajectory-msd-diffusion-review
description: "Review translational mean-square displacement and diffusion with physical saved-frame times, periodic unwrapping, dimensionality and scaling-window checks."
---

# Review trajectory diffusion from MSD

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Match the producing topology, trajectory, species, unit-cell series and physical frame spacing. Keep separate trajectories separate. Use whole-molecule centers where appropriate and specify any physically justified reference-frame or drift subtraction.
2. Use a no-jump reconstruction compatible with the cell and saved-frame spacing. Establish that temporal displacements can be resolved. Fixed-box minimum-image unwrapping does not automatically apply to changing or triclinic cells. Check known wrapped paths and withhold an estimate when physical timestamps are unavailable.
3. Compute lagged displacements over usable origins in the requested dimensions. Record the lag support and units. Compare plausible linear windows and fitted offsets, avoiding ballistic, transient or noisy long-lag regimes. Use the slope divided by twice the dimensionality to report a diffusion coefficient.
4. Test direct and accelerated calculations, and use an appropriately sampled reference with a known diffusion coefficient. Report block or replicate uncertainty and finite-size treatment when interpreting physical diffusion.

[MDAnalysis Einstein MSD](https://docs.mdanalysis.org/stable/documentation_pages/analysis/msd.html), [GROMACS MSD dimensionality](https://manual.gromacs.org/documentation/2025.1/reference-manual/analysis/mean-square-displacement.html)

## Execution and evidence

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-msd-diffusion-review.md)
