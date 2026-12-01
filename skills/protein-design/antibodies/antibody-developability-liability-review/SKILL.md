---
name: antibody-developability-liability-review
description: "Use when interpreting antibody developability descriptors, sequence liabilities and assay evidence across molecular formats and reference distributions."
---

# Antibody developability and sequence liabilities

Define the actual format (Fv, Fab, full IgG, VHH or multispecific), paired sequence, construct, formulation/pH/ionic strength, concentration and desired measured endpoint. Developability includes distinct properties; binding affinity, expression, aggregation, viscosity, polyreactivity, stability and pharmacokinetics are not one label.

For TAP/TAP2, record exact protocol/version, structure and CDR definitions, surface/patch procedure and dated clinical-stage reference distribution. Use the native metric implementation before claiming a TAP score. TAP flags identify atypicality relative to the selected reference distribution, so a flag requires follow-up on the measured endpoint. Changing the structure predictor can change exposure and patch metrics and therefore the fitted thresholds. Keep the predictor, CDR-vicinity definition and reference distribution matched when comparing results, as in the [TAP2 Methods and limitations](https://pmc.ncbi.nlm.nih.gov/articles/PMC10774428/#Sec12). Hand-coded charge, motif, C-alpha contact or supplied-threshold checks are not equivalent to TAP. Do not transfer paired-Fv thresholds automatically to VHH, multispecifics, full-IgG behavior or clinical outcomes.

Report potential sequence liabilities with positions and structural context. A glycosylation motif does not prove an occupied glycan; a potential deamidation site does not quantify degradation. Exposure, local conformation, process/formulation conditions and assay duration can change practical significance. Keep sequence flags distinct from measured damage.

Interpret predictions together with orthogonal experimental evidence and uncertainty. Preserve assay/readout, units, concentration, buffer, temperature, replicates, censoring and sequence/lot lineage. Distinguish thermodynamic unfolding from colloidal instability and self-association. Aggregation and viscosity tests can interrogate different mechanisms.

For predictive evaluation, audit exact source overlap, repeat antibody sequences, germline/clonotype similarity, study/formulation and molecule formats before splitting. Report usable independent antibodies with each required endpoint, not headline rows or every assay well as independent. Compare simple sequence/physicochemical baselines with PLMs under matched splits. No general developability accuracy is established by this procedure; its motif/flag controls only exercise bookkeeping.

## Sources and qualified scope

Read [public source metadata](../../../../citations/by-skill/antibody-developability-liability-review.md) when choosing an engine, interpreting a metric or reporting evidence. Local controls are explicitly distinguished from native model execution.

Return potential liability positions/context, actual native descriptor provenance when available, and the assay evidence/gap table for the requested endpoint. The absence of native TAP descriptors does not prevent sequence motif annotation, but those annotations cannot be labeled TAP scores or measured degradation. Preserve format-specific reference distributions and independent antibody counts.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/antibody-developability-liability-review.md)
