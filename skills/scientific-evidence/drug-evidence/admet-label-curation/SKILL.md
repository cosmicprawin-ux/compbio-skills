---
name: admet-label-curation
description: "Curate ADMET benchmark labels with task-specific endpoint definitions, transformations, assay provenance and leakage control."
---

# Admet Label Curation

Use for scientific preparation or audit of ADMET labels and benchmarks, especially TDC. Choose a named task and release; ADMET is a collection of heterogeneous endpoints, not one interchangeable outcome.

Read the task page, original assay paper and benchmark specification together. Record measurement entity, organism, cell/assay system, temperature/pH/time where available, administration route and experimental protocol. Caco-2 cell permeability is an in vitro proxy; PAMPA lacks active/efflux transporter biology. P-gp inhibition and substrate status, CYP inhibition and substrate status, plasma protein binding, solubility and clearance must retain their own labels and definitions. In vitro assay labels do not establish clinical safety.

Preserve raw value, censoring relation, original units, any transformation, class threshold and direction (what 0/1 means). A unit string such as cm/s on a summary table is insufficient to establish whether the supplied values are raw permeability, log10(cm/s), or log10 in scaled permeability units. Converting log10(10^-6 cm/s) to log10(cm/s) requires subtracting six; do not guess the scale from plausible numeric ranges. The conversion examples here are synthetic mathematical checks, not validation of downloaded TDC labels.

Use the benchmark's stated split and metric when reproducing it, then disclose any additional grouping needed for the scientific use. Group duplicate parent structures, stereo/tautomer variants under the chosen identity policy and repeated source measurements before assigning folds. Scaffold separation reduces one leakage route; it does not guarantee absence of shared experiments, temporal leakage or training-set overlap.

Record cleaning and task-specific missing-label exclusions, conflicting repeated measurements and post-filter group counts. Do not turn published headline size into usable independent sample count. Dataset pages may state 'Not Specified' near general licence links; preserve that ambiguity rather than assigning a blanket TDC data licence.

Return a task card, label dictionary, unit/transform audit, provenance graph and group-level split audit. Query examples in documentation are not evidence of current API availability. This archive contains documentation, not benchmark datasets or predictions.

Read [public source metadata](../../../../citations/by-skill/admet-label-curation.md) for saved-document identifiers, claims, locators and coverage gaps relevant to this workflow. Documents can be archived without being fully read; the citation map identifies the selected passages actually used. Resource rights and documented APIs are snapshots, not live service tests. Use only free public access permitted for the current task.

## Applying the evidence to the requested task

A documentation or label-dictionary audit can finish without downloading the benchmark. Keep unresolved source scale, licence or processing questions attached to the affected task/version and field; do not guess them from plausible values.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/admet-label-curation.md)
