---
name: xray-electron-density-validation
description: "Reconstruct and verify archived X-ray validation maps from phased coefficient files, matched coordinate metadata, and observed diffraction records."
---

# Pair and verify X-ray electron-density maps

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Verify the deposition and model revision, crystal cell, space-group setting and coordinate frame across the structure, validation report, observed reflection file and coefficient files. Keep observed amplitudes or intensities and their errors with the original data.
2. Identify the documented coefficient amplitude and phase pair for each map. Check finite values, missing markers, Miller indices and resolution coverage. Preserve omitted rows and reasons in the run receipt.
3. Transform the complete phased coefficient pairs onto a crystallographically compatible grid. Record units, grid axes, sampling, and normalization. Gemmi transform_f_phi_to_map expects phases in degrees; sample_rate=3 requests real-space sampling near d_min/3, and the actual grid can expand for reflection coverage, space-group restrictions and FFT factors. Preserve physical density separately from any later sigma-normalized display map. Export each map with its role and verify voxel values and metadata after reopening.
4. Check the coordinate-to-grid alignment with an explicit probe, such as periodic interpolation at atom sites and a shifted-site control. Archive map and sampled-density data with the result. A model-phased map can support a spatial alignment audit. Use the appropriate metrics and independent evidence for model quality or ligand interpretation.

[RCSB map coefficient guide](https://www2.rcsb.org/docs/general-help/electron-density-maps-and-coefficient-files), [Gemmi reflection APIs](https://project-gemmi.github.io/python-api/gemmi.ReflnBlock.html)

## Additional decision checks

- For experimental validation beyond basic readback, read [public source metadata](../../../../citations/by-skill/xray-electron-density-validation.md). Bind maps/reflections/validation reports to the same coordinate revision, physical grid and experimental method.

These checks preserve the original native/evidence scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/xray-electron-density-validation.md)
