---
name: thermal-proteome-target-engagement
description: "Use for CETSA, TPP-TR, TPP-CCR or 2D-TPP analysis plans and interpretation, with replicate-aware curves, abundance controls and target-engagement evidence."
---

# Thermal proteome target-engagement analysis

Identify the assay before fitting: CETSA/TPP temperature range, isothermal concentration range and two-dimensional temperature-by-dose data are different designs. Record compound identity and form, target/construct, intact cell versus lysate/tissue, cell line, exposure time, temperature/dose units, soluble-fraction readout, TMT channels, MS runs and biological versus technical replicates. Retain the original configuration and missing-value codes; zero-dose vehicle is not a missing measurement.

Check channel-to-condition mapping, reference channel, sample loading and normalization before comparing curves. Track total protein/low-temperature abundance where available. A global abundance or solubility effect may resemble stabilization; normalization does not resolve every confounder. Do not count temperature points, peptides, TMT channels or MS fractions as independent biological replicates.

For a supported simple melting transition, report an apparent Tm with fit window, uncertainty and fit quality. Withhold extrapolated Tm from unbracketed/flat curves. Do not discard a reproducible profile effect solely because it lacks a Tm shift. NPARC compares whole temperature curves; TPP2D/DLPTP models concentration responses across temperatures. Choose a version-matched method and preserve its null model, replicate/run structure and missingness treatment. A toy sigmoid or generic BH correction is not these native algorithms. NPARC estimates the null degrees of freedom empirically because theoretical independent-residual assumptions can fail for curve data. TPP2D estimates its null/FDR using bootstrap fits; a demonstration with a small bootstrap count is not an analysis-quality setting.

Evaluate statistical evidence across the declared tested family with an appropriate null distribution and multiplicity control. Report effect size, direction, coverage, replicate reproducibility and filters alongside adjusted significance. Complete-curve filters from a particular vignette are example-specific, not a universal requirement for ten temperature points. Missing measurements are not zero soluble protein; any imputation needs a mechanism and sensitivity analysis.

A stability change supports a context-dependent thermal response. It may reflect direct binding, complexes, downstream effects, expression or solubility changes. No shift does not exclude binding. Keep candidate target engagement separate from affinity, residence time, mechanism and efficacy; use orthogonal biochemical, competition or genetic evidence before strengthening the claim.

Return the experimental design/lineage table, accepted/rejected profiles, model/normalization settings, corrected statistical results and qualified target list. Read the source notes for archived/current version differences and tested scope.

## Sources and qualification

Read [public source metadata](../../../../citations/by-skill/thermal-proteome-target-engagement.md) for version-specific references and limitations. Use the separate execution profile for tested commands and native scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/thermal-proteome-target-engagement.md)
