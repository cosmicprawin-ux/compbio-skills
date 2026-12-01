---
name: single-cell-cell-calling-qc
description: "Review single-cell or single-nucleus cell calling and QC using observed assay-specific distributions while preserving counts and flags."
---

# Single cell cell calling qc

Distinguish unfiltered droplets from a cell-filtered matrix. A filtered-only archive can support post-count QC, but cannot reproduce empty-droplet calling or characterize all original background barcodes. Require chemistry/capture, expected biology and compatible raw background before a native calling method is selected. Do not infer chemistry or use generic trimming on barcode/UMI read segments.

Inspect total counts, detected genes and a feature-aligned mitochondrial fraction per relevant sample/capture. Confirm species/feature namespace before identifying mitochondrial genes; gene IDs need an annotation map rather than an MT-prefix test on arbitrary IDs. Define zero-library fractions as unavailable, not zero percent. Use distributions, diagnostic plots and expected cell/nucleus biology to justify any thresholds. Low-RNA populations, large cells and high-mitochondrial tissues need context.

Keep initial QC flags and scores with original cells, features and counts. An outlier rule is a review signal until justified for that dataset; do not delete cells solely to get cleaner clusters or copy another tissue's cutoffs. Document overlapping flags, exclusions, retained cells and sensitivity of rare populations. Preserve sparse matrices and verify full keyed count/feature identity after export.

Validate the supplied count representation and exact keyed export/readback separately from raw cell calling, ambient correction, biological donor replication or a universal QC threshold.

Read [public source metadata](../../../../citations/by-skill/single-cell-cell-calling-qc.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

Return QC calculations, overlapping flags, justified exclusions and full keyed count/feature readback. A filtered-only archive supports that bounded task even when background-droplet calling cannot be reconstructed. Unknown zero-library mitochondrial fraction stays unavailable.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-cell-calling-qc.md)
