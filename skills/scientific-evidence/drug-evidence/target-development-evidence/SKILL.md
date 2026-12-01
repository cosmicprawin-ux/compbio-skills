---
name: target-development-evidence
description: "Trace TTD drug-target and development annotations to their biological evidence, source release and drug-specific status."
---

# Trace target and development evidence

Use this for TTD target-drug-disease context and development-stage annotations. Freeze the source release and preserve stable target/protein identifiers, compound-specific identity, target partners/isoforms, disease context, activity endpoint, evidence role and source date.

TTD2026 combines mutation-derived target-disease associations, transcriptomic analyses, perturbation profiles and drug activity/clinical annotations. Keep these layers distinguishable. A differential expression association or perturbation response is evidence of that analysis; it is not by itself a causal disease claim or a measured binding constant.

The source paper defines target classes using the highest associated drug development category: a successful target is targeted by at least one approved drug, with other classes described separately. Do not transfer that target class to every compound associated with it. Review each drug-target association's own status, mechanism, indication, jurisdiction/date and supporting record.

TTD states that clinical profiles use sources including Drugs@FDA, ClinicalTrials.gov and company reports. Preserve these source roles. A trial registration, company development claim and regulatory approval document carry different assertions; identify the exact drug/product and indication before stating approval. The saved FDA about page explains its scope, but this collection reviewed no individual approval.

Retain source measurement or analysis lineage: an imported ClinVar/GEO/TCGA/clinical annotation can occur in multiple resources. Resource agreement may reflect the same original evidence. Target/compound counts in the update paper are release-specific coverage, not independent labels.

Read [public source metadata](../../../../citations/by-skill/target-development-evidence.md) cell-08,cell-09,cell-13. Current TTD app/API availability and database-wide rights were not validated. The illustrative helper reviews declared metadata only; it makes no approval/efficacy classification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/target-development-evidence.md)
