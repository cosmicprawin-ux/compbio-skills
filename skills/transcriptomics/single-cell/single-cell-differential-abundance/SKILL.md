---
name: single-cell-differential-abundance
description: "Review cell-composition changes with independent samples, explicit denominators, paired designs and compositional limitations."
---

# Single cell differential abundance

Define whether the endpoint is a named cell-type fraction, a neighborhood/state abundance or absolute tissue abundance. Captured cells are a sampling/processing outcome; a change in their proportions does not establish absolute cell numbers in tissue.

Preserve the biological sample/donor and capture/assay design, total retained measured cells, label provenance and each population count. Declare the denominator and whether unknown/filtered populations are included. Avoid changing that denominator silently when a separate pseudobulk-expression support filter excludes small groups. A missing group may be an observed zero only when the sample/population counting universe is actually defined.

Choose a replicate-aware compositional/neighborhood method suited to the question. scCODA/tascCODA and Milo are documented options, not natively executed by this procedure. The native numerical demonstration uses exact within-donor sign flips of paired sample fractions with a declared exchangeability assumption and BH across the eight supplied types. This is a small worked-example contrast, not a replacement qualification for those full methods.

Report effect sizes, sample support, denominator and reference-population assumptions, exact/permutation settings, multiple-testing scope and uncertainty/limits. Related fractions are compositional and not independent cell events. No-discovery or insufficient replication is a legitimate result. Separate composition shifts from within-cell-type differential expression, unknown capture effects and biological causality.

Read [public source metadata](../../../../citations/by-skill/single-cell-differential-abundance.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

## Practical result and retained limits

The retained composition example uses all 24,673 processed cells grouped by donor-condition across eight supplied types. Its separate pseudobulk expression filter drops 21 small groups; do not silently reuse that reduced expression universe as the abundance denominator. Record observed zeros only within a defined sample/population universe, preserving unknown or filtered groups separately. Return donor-paired fraction effects, denominator/count/support tables, exact sign-flip and multiple-testing specification, and a legitimate no-discovery or insufficient-replication outcome.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-differential-abundance.md)
