---
name: structure-figure-provenance
description: "Build or audit a structure rendering with quantitative panels using exact coordinate selections, traceable scene settings and editable exports."
---

# Build a reproducible structure figure

Bind each panel to its exact model/variant/state/sample, source artifact/digest, chain/residue/atom selection and numbering map. Record the selection rule and source table, renderer/version, transforms and camera. A native confidence rank and an ensemble-central representative use different selection semantics; label them accordingly.

Compute quantitative panels from the coordinates and selection actually represented. Preserve units, metric definitions, color scale and mapping between coordinate IDs and plotted labels. Check invariants appropriate to that quantity: a same-selection pairwise distance matrix should be symmetric with a zero diagonal; a rectangular cross-selection matrix need not be. Use numeric readback to establish values and scene/selection evidence plus visual inspection to establish intended molecular content. Nonblank pixels and correct image dimensions alone prove neither.

For comparisons, make camera, selections and color scales comparable when the question requires it, and document intentional differences. Distinguish transformations used only for display from those defining a structural measurement. Generated samples, confidence rankings and biological replicates are different evidence.

Preserve native scene/renderer assets, source raster, plotting code and editable vector labels. For publication deliverables export useful vector files and a PNG preview; requested format or supplied template controls the deliverable. Use the user's figures4papers Matplotlib workflow when it fits quantitative plots, alongside the molecular renderer. Keep upstream attribution and license with reused code; it is not a molecular-rendering requirement.

Return the figure and its panel-to-source record, export checks and unresolved content/measurement limitations. Read [public source metadata](../../../../citations/by-skill/structure-figure-provenance.md) for relevant detail; original methods remain attributed in that source record. [public source metadata](../../../../citations/by-skill/structure-figure-provenance.md) retains bounded 1CRN trace/distance-map evidence; a renderer result on one platform does not establish availability on another. This revision performs no new rendering.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/structure-figure-provenance.md)
