---
name: bulk-rnaseq-identity-model-intake
description: "Validate bulk RNA-seq count and sample identities, reference lineage, model rank and contrast estimability before differential-expression fitting."
---

Require a count representation declaration, feature namespace, organism, assembly/annotation versions and sample metadata. Preserve source files and checksums. A public processed table may be raw assigned counts, estimated counts or normalized abundance; choose the supported importer/model for its actual representation. Do not round normalized abundances into fabricated read counts. Gene length and annotation columns are not samples.

Reject duplicate, blank or placeholder sample identifiers and require exactly matching count-column and metadata-row sets. Reorder metadata by an explicit exact-identity join, then assert equality of ordered identifiers. Do not silently strip prefixes, guess joins from titles or select a convenient intersection. Intentional exclusions need a named ledger and a new declared sample set.

Declare categorical levels/baseline separately from numeric covariates. Reject booleans, nonfinite numbers, missing/unknown values and container metadata. Treat numeric-looking labels as categorical only by explicit choice; do not silently convert unknown age/batch to zero or infer complete metadata from field presence.

Construct the actual model matrix after the declared exclusions and factor encoding. Check rank, residual degrees of freedom and the requested contrast. A contrast is estimable only if it lies in the row space of the design matrix. Full rank and positive residual degrees of freedom are intake gates for the ordinary count-model workflow here. A particular estimable contrast does not make a redundant parameterization ready for a package that rejects rank deficiency.

Cross-tabulate condition with technical covariates. Perfectly dependent columns cannot separate effects; dropping a confounded batch term does not establish an unbiased condition estimate. Redesign, restrict the scientific comparison with its limitations, or record the nonidentifiability.

The public twelve-library GSE60450 audit retains all lineage records. The selected six basal libraries support a three-stage design algebraically. Deposited filename lane tokens are collinear with cell type in the full table; that is a matrix property of supplied covariates, not proof of a lane-caused effect. Lane numbers can repeat across flowcells. Cross-population donor pairing remains unknown. Rank checks establish neither biological independence nor adequate power.

Read [public source metadata](../../../../citations/by-skill/bulk-rnaseq-identity-model-intake.md) for the tested positive/negative cases.

## Practical result and retained limits

Return the declared count representation and exact ordered sample join, exclusions, encoded model matrix/rank/residual df, contrast projection result and condition-covariate cross-tabs. The GSE60450 basal-only six-library design has rank 3 / residual df 3; supplied all 12 lane/cell-type tokens give rank 4 of 5 and cannot support the ordinary declared model. A particular contrast calculation or descriptive count audit may still be reported with its limitations; it does not certify a package-rejected redundant fit. Keep cross-fraction donor pairing unknown.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-identity-model-intake.md)
