---
name: fret-distance-analysis
description: "Interpret corrected FRET efficiencies and distance distributions with explicit Förster radius, dye-position assumptions, and uncertainty."
---

# Review FRET distances

1. Record the dye pairing, measurement modality and Förster radius with its assumptions. Apply experimental background, leakage, direct-excitation and detection corrections using the instrument's convention and controls. Distinguish sensitivity to these corrections from uncertainty in the Förster radius.
2. Check efficiency bounds and apply the Förster relation with consistent units. Near efficiency limits, report sensitivity or bounds instead of treating an unstable inversion as a precise distance. Include uncertainty in the efficiency and R0 and check their covariance when relevant.
3. For an ensemble comparison, use a measurement-compatible dye accessible volume or position distribution and the relevant dynamic averaging regime. Compare efficiencies in observable space. An apparent distance from mean efficiency and an arithmetic mean of distances are different estimands.
4. A coordinate anchor separation is a geometry proxy until the labeling geometry and dye model are established. Preserve the distribution and the underlying model identifiers.

[Multi-laboratory FRET benchmark and distance conventions](https://doi.org/10.1038/s41592-018-0085-0)

## Applying the evidence to the requested task

For a mathematical efficiency-to-distance conversion, state the supplied R0 and corrections as assumptions and return the resulting value/sensitivity. An experimental dye-distance or ensemble claim additionally needs the compatible labeling/averaging model. Preserve this distinction in the output rather than requiring experimental data for arithmetic.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/fret-distance-analysis.md)
