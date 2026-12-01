---
name: curate-enzyme-kinetic-parameters
description: "Curate condition-aware kcat, Km, Vmax and related enzyme-kinetic observations from BRENDA, SABIO-RK or source papers while preserving parameter meaning, censoring and experimental lineage."
---

# Curate enzyme kinetic parameters

Use for a requested set of observations or supplied exports. Read [public source metadata](../../../../citations/by-skill/curate-enzyme-kinetic-parameters.md) (C01–C05, C09–C10) and inspect the original parameter definition. BRENDA is enzyme-centred; its current site also exposes prediction sections. A database accession alone does not establish that a value was experimentally measured.

Retain one observation per enzyme construct, reaction direction, parameter definition, substrate/co-substrate context and assay. Record source DOI, table/figure/assay locator, database record/release/retrieval date, organism/strain, sequence accession/version, mutations/tags/PTMs, subunit or oligomer basis, all substrates/products/cofactors and their roles, pH and measurement temperature, assay temperature, buffer/ionic context, model/equation, varied versus fixed concentrations, fit method and uncertainty/replicates. Use explicit unknowns; an EC number is a reaction classification, not a unique enzyme construct. Keep measured, source-fitted, curator-derived and predicted labels distinct.

Normalize supported units without changing endpoint identity. Km and Kd both have concentration units but different meanings; never relabel one as the other. Keep S0.5 and Hill coefficients with the defining model. kcat is a turnover rate; Vmax can be an amount rate, concentration rate or mass-specific activity. Derive kcat only from an appropriate Vmax and a known matching molar enzyme quantity from the same assay with a stated active-site/subunit/oligomer basis. Mass concentration alone does not provide this. Do not infer a universal Michaelis–Menten equation for cooperative, reversible, multi-substrate or inhibited systems.

Preserve `<`, `<=`, `>` and `>=` and detection limits. “Not detectable” with no limit is unknown, not zero. Do not convert a censored ratio to an exact point or log-transform zero. Reject booleans, nonfinite measurements and unsupported units rather than silently coercing them.

Before combining values, compare constructs, organism, substrate structures/roles, reaction direction, pH, temperature, buffer/cofactors, concentrations and model. Missing conditions do not prove matching conditions. Conflicting observations remain separate with source context. A BRENDA row and SABIO row extracted from the same paper/assay are two database views of one observation. Record the original assay locator; different papers can also reuse earlier data. Never count database rows as independent samples.

Return a curated table plus a decision log: original value/unit/relation, canonical value/unit, endpoint, context, evidence class, provenance and unresolved issues. Declare a supported unit vocabulary, preserve every conversion/rejection and review unsupported units separately. Arithmetic/readback checks do not validate a live database or certify the experiment.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/curate-enzyme-kinetic-parameters.md)
