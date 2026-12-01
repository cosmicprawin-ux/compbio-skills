---
name: cryoem-map-validation
description: "Review cryo-EM map/model pairing, physical registration and available half-map or model-map evidence with explicit provenance and interpretation limits."
---

# Validate cryo-EM map/model evidence

Start from the requested claim and available artifacts. Bind model/map accessions and revisions, primary/half-map/mask roles, physical grid shape, spacing, axis order, starts and origin before interpolation or FFT. Keep original and processed/sharpened maps distinct. Under the [MRC2014 specification](https://www.ccpem.ac.uk/mrc-format/mrc2014/), NX/NY/NZ count columns/rows/sections, while MAPC/MAPR/MAPS map those axes to X/Y/Z and MX/MY/MZ describe the sampling grid. Do not substitute stored-array dimensions for sampling intervals when computing physical spacing. Record the reader and producer interpretation of starts and ORIGIN. Header dimensions alone do not determine data handedness, which the standard leaves unspecified; verify registration against known structural features and the producing software.

Choose the supported review:
- With a primary map and model, inspect registration and geometry and compute a declared model-map measure when supported. Missing half-maps limit independent resolution assessment; they do not prevent a useful, clearly scoped pairing or local-fit review.
- With two half-maps on a verified common physical grid, compute/report shell-wise FSC with shell definitions, Nyquist frequency, threshold, mask and correction settings. Distinct hashes establish distinct files, not independent reconstruction. Call independence unknown unless particle/orientation/reference lineage supports it; do not silently relabel an unmasked calculation as deposited masked/corrected FSC.
- Assessing model overfit against halves also requires the model's refinement lineage. This is separate from reconstruction independence.

For model-map interpretation, compare complementary CCmask, CCvolume and CCpeaks with their region definitions when available. A partial model can fit its local density while leaving much of the map unexplained; CCbox depends on box size. Combine fit with stereochemistry, occupancy/ADP plausibility, local resolution/sharpening and registration. Preserve a shifted-coordinate control or a dedicated registration/fit metric, out-of-grid policy, and any deposited-curve comparison under its actual settings.

No universal CC/FSC cutoff certifies model accuracy. Held-out-half agreement can expose fitting noise yet miss incorrect atoms in real density; fitted-model spread reports precision under sampling/refinement limitations. Report unavailable checks as unavailable instead of inventing a pass or failing unrelated checks.

Return pairing/grid provenance, available evidence and settings, conflicting results and the strongest supported interpretation. Read [source notes](../../../../references/guide-dacce0ab5eb30852.md) for bounded literature support. [public source metadata](../../../../citations/by-skill/cryoem-map-validation.md) retains the 23WJ/EMD-67082 registration/unmasked-FSC scope; it does not establish an independent refinement audit or general subtomogram gold-standard validation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/cryoem-map-validation.md)
