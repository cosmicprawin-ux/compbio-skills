---
name: protein-ftir-raman-review
description: "Check protein FTIR and Raman spectrum axes, acquisition context, baseline assumptions and amide-band coverage before comparing spectra or interpreting secondary structure."
---

# Review protein FTIR and Raman data

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Record protein identity, preparation, solvent, temperature and acquisition mode. For IR, distinguish ATR from transmission, absorbance from transmittance and fractions from percent transmittance. For Raman, record excitation wavelength, substrate, laser power, exposure and any surface enhancement. Retain water and buffer references where measured.
2. Validate the wavenumber axis in inverse centimetres, monotonic ordering, duplicates, finite values and resolution. Identify non-spectral sample or class columns explicitly. Check the region required by the proposed analysis and compare spectra on a common calibrated grid.
3. Preserve raw and processed intensities separately. For transmission IR, A = −log10(Tfraction). Document buffer subtraction, baseline anchors, smoothing and normalization. Inspect whether these choices alter the band position or area. An endpoint line is a descriptive baseline whose adequacy must be checked for the sample.
4. Report descriptive band maxima and integrals with their preprocessing choices. Secondary-structure fractions require a validated assignment or reference model and evidence that acquisition conditions match its use. Keep IR, conventional Raman and SERS response assumptions explicit.

## Additional decision checks

- For spectroscopic forward interpretation, read [public source metadata](../../../../citations/by-skill/protein-ftir-raman-review.md). Preserve acquisition/correction conventions and forward-model assumptions for FRET, CD and vibrational spectra.

These checks preserve the original native/evidence scope.

## Retained interpretation checks

Preserve acquisition/correction conventions and forward-model assumptions for FRET, CD and vibrational spectra. C-alpha anchor distances are geometry proxies; processed spectra and descriptive integrals do not alone establish experimental dye distances or quantitative secondary-structure fractions.

## Historical qualification

Axis/window conversion and descriptive baseline checks do not establish quantitative structure fractions or general Raman behavior. Reject duplicate/truncated axes and retain sample/substrate/readout context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-ftir-raman-review.md)
