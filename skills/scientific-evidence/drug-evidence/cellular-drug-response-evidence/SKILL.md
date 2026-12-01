---
name: cellular-drug-response-evidence
description: "Curate GDSC and PRISM cellular response evidence with assay, dose-response, identity, release and replicate context."
---

# Curate cellular drug-response evidence

Use GDSC and PRISM for cell-context drug-response questions. Preserve assay readout and cellular context separately from direct molecular binding measurements. The source case in the original GDSC paper uses72-hour viability; it does not define all present-day releases.

Freeze source release, exact file/README hashes, screen identifier, drug-batch/structure identity, mapped cell-line identity/STR flags, dose units and tested range, exposure, replicate type, preprocessing and metric definition. PRISM READMEs distinguish original versus reassigned cell identifiers and technical redos; do not concatenate a redo with an original as an independent experiment.

The saved PRISM primary processing defines log2-fold-change against controls. Its secondary README calculates relative viability as2 raised to that value. Preserve this transform: natural log and log10 are different. Relative viability above1 is possible and should not be silently clipped. a separately chosen implementation implements only this explicitly declared transform and rejects booleans/nonfinite values.

Keep IC50, EC50, AUC, raw fluorescence, log-fold-change and fitted response distinct. Fitted estimates beyond the tested concentration range need an extrapolation/censor qualifier. Compare AUC only with matching response scale, dose axis/range, normalization and integration definition; a common column name alone is insufficient.

The secondary README labels a curve IC50 with viability50, while processing describes2^log2-fold-change. Verify the actual release's curve-response scale before recomputing IC50. Do not silently resolve this documentary ambiguity, infer asymptote meaning from column names, or implement a four-parameter fit from this collection alone.

The resource landing page and linked secondary README also report different cell-line totals. Retain both version-qualified statements; neither establishes a current portal-wide count. Group screening/redo/replicate and shared compound/cell/model lineage explicitly before any train/test split; no post-filter independent sample size was established here.

Construct explicit normalized records with chemical/cell-state identity, measured or predicted endpoint, units, censoring, assay context and source lineage. A normalized row check is not a native GDSC/PRISM parser, live API validation or clinical efficacy evidence. Do not require an omitted script/archive to review the supplied evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/cellular-drug-response-evidence.md)
