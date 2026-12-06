---
name: hdx-ms-peptide-uptake-review
description: "Review peptide-level HDX-MS uptake across conditions and exposure times with baseline, charge and replicate checks."
---

# Review peptide-level HDX-MS uptake

1. Match construct and condition, peptide sequence and bounds, modification, charge, exposure units, and measurement file. Separate undeuterated (zero-exchange) and maximally labelled controls from exchange time points; an untreated/apo condition is not automatically an undeuterated baseline. Record the supplied metadata for technical and biological replicates and any missing matches.
2. At fixed charge, the uptake mass shift in Da from raw centroid m/z is charge times the change from a matched undeuterated centroid; keep mass uptake distinct from an exact count of incorporated deuterons. Compute each state's baseline and uptake before subtracting conditions. Report the sign convention, replicate counts, and uncertainty components. Keep charge states and overlapping peptides visible.
   An overlap supports localization at the available peptide resolution.
3. Treat missing baselines or unmatched condition/time pairs as unavailable. Track overlap and distinguish independent experimental runs from repeated measurements and different charge states. Carry baseline uncertainty through inference when it can be estimated and record any shared controls.
4. Interpret an observed uptake change with labeling comparability, back-exchange, and measurement uncertainty in view. Use justified significance thresholds or models, and state any multiplicity adjustment. Preserve peptide-level evidence and the measured time course.
   Inspect isotopic envelopes when EX1 or mixed/bimodal exchange is present: a centroid can conceal separate populations, so retain population-resolved evidence or explicitly limit the interpretation to centroid uptake.

[Community HDX-MS recommendations](https://doi.org/10.1038/s41592-019-0459-y), [HaDeX2 example and variables](https://cloud.r-project.org/web/packages/HaDeX2/vignettes/usage.html)

## Applying the evidence to the requested task

For processed-only sources, identify unavailable raw calibration, baseline uncertainty and back-exchange evidence. Report descriptive matched uptake at the supported peptide/time/charge resolution; significance or residue-level inference needs the corresponding uncertainty and localization evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/hdx-ms-peptide-uptake-review.md)
