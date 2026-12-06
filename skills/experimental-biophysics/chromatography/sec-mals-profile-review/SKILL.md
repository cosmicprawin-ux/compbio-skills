---
name: sec-mals-profile-review
description: "Review SEC-MALS detector alignment, concentration support, molar-mass and dispersity estimates, and peak identity caveats."
---

# Review SEC-MALS profiles

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Retain detector channels and acquisition order, units, peak limits, dispersity conventions, mass calibration, and concentration metadata. Record the refractive-index increment or extinction coefficient, mobile phase, and any calculation-specific assumptions.
2. Confirm baselines, detector delays and relevant band-broadening corrections. Validate with an appropriate standard under the matching column, buffer and flow conditions. Establish detector normalization/alignment and band-broadening corrections from that control; do not tune them against an unknown sample to force its expected mass.
   Check alignment and flag slices whose concentration channel cannot support a stable mass estimate.
3. Inspect mass across each peak alongside peak integration and scattering residuals. Keep elution position, concentration or UV fraction, and inferred stoichiometry separate. Compare weight-average and number-average masses only with the recorded analysis conventions. Weak concentration, coelution and uncertain radius estimates need explicit scope.
4. If only a published peak table is available, audit its arithmetic and source fields. Reserve raw detector processing or stronger mass interpretations for data that contain the relevant signals and metadata.

NIST SEC protocol — `https://www.nist.gov/system/files/documents/2023/08/31/SEC_Protocol_26082023.pdf` (external viewer only)

## Historical qualification

Distinguish processed peak summaries from raw detector traces. Preserve refractive-index/low-signal warnings, detector-delay alignment and withheld slices. A synthetic delay/readback control cannot validate a processed experimental table as raw-detector evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/sec-mals-profile-review.md)
