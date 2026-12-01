---
name: circular-dichroism-spectrum-qc
description: "Review protein far-UV circular dichroism wavelength coverage, blanks, normalization metadata and processed reference spectrum alignment before interpretation or secondary-structure fitting."
---

# Review protein circular dichroism spectra

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Preserve sample, matched blank and individual scans with accession, temperature, buffer, concentration, optical pathlength and declared units. Record the high-tension or absorbance trace when available. Compare usable wavelengths to the instrument's stated limits and inspect replicate disagreement before averaging.
2. Identify wavelength and signal columns explicitly. Verify consistent ordering, monotonic spacing and compatible grids across replicates and blank. Preserve exclusions due to saturation or absorption. For a proposed deconvolution, compare the remaining interval and sampling to the specific reference set.
3. Subtract the matched blank in the raw signal unit. For mdeg, Δε per mole of residues equals corrected mdeg divided by 32980 times residue molarity in mol/L times the pathlength in cm. Confirm how residue molarity was obtained, including whether the source uses a per-residue or per-backbone-amide basis and which sequence/mass was used; do not silently switch between residue-count conventions. Check whether a processed input is already normalized. Track any conversion independently of estimated structure fractions.
4. For reference matrices, bind each spectrum column to its protein identifier and independent class labels. Verify coverage, finite values and expected rounding or class constraints. Record instrument-level assessments or fits only when the required data and validated fitting method are present.

## Additional decision checks

- For spectroscopic forward interpretation, read [public source metadata](../../../../citations/by-skill/circular-dichroism-spectrum-qc.md). Preserve acquisition/correction conventions and forward-model assumptions for FRET, CD and vibrational spectra.

These checks preserve the original native/evidence scope.

## Bounded task handling

When only a processed reference matrix is supplied, perform grid/identity/label QC and identify the unavailable raw blank, high-tension and concentration evidence. Do not describe that result as a completed instrument-quality audit. For mdeg conversion use Δε = corrected_mdeg / (32980 × residue_molarity_M × pathlength_cm); retain the concentration basis and avoid normalizing an already normalized spectrum twice.

## Retained interpretation checks

Preserve acquisition/correction conventions and forward-model assumptions for FRET, CD and vibrational spectra. C-alpha anchor distances are geometry proxies; processed spectra and descriptive integrals do not alone establish experimental dye distances or quantitative secondary-structure fractions.

## Historical qualification

Column/label alignment and synthetic blank/normalization arithmetic do not assess a raw instrument trace or validate a secondary-structure fit. Preserve the actual wavelength, units, concentration/pathlength and structure-label provenance.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/circular-dichroism-spectrum-qc.md)
