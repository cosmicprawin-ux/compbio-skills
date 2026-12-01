---
name: virtual-screening-benchmark
description: "Run a reproducible docking enrichment benchmark with explicit active and decoy labels, frozen inputs, failure accounting and matched ranking baselines."
---

# Verify a virtual-screening benchmark

Freeze target, receptor state, site/box, ligand chemical forms, label eligibility, preparation, cohort IDs/order and any control split before scoring. Keep measured inactives distinct from designed decoys. Count exact/chemical-state duplicates, contradictory labels and scaffold/protein relatedness; preserve exclusions and assay provenance.

Use one declared preparation/search protocol per comparison arm, retaining source graphs/atom maps, score direction, engine/checkpoint version, search budget and seed. Native redocking and cross-docking or apo/holo receptor arms answer different questions. Keep all attempts, preparation/docking failures and zero-feature cases with label-specific counts. Preserve the original cohort denominator and state the policy for unscored compounds and ties.

Compare methods on matching eligible compounds and declared metrics. Report prevalence, ROC AUC and average precision for their global-ranking question. Predeclare the experimentally useful top-ranked count/budget and report early enrichment or a justified weighted early metric with its parameters, prevalence, tie policy and uncertainty (SD-26). ROC AUC alone does not establish better early retrieval, and differently configured BEDROC values are not automatically comparable. No paper-derived universal alpha or minimum cohort size is imposed.

Trace active/inactive labels to dose-response assays and filtering metadata. Document frequent-hitter/artifact handling and train/test similarity bias, including ligand-only or nearest-neighbor baselines where relevant (SD-27). Dataset branding does not prove a future split unbiased. Preserve the exact HAL LIT-PCBA v1 manuscript scope; acceptance equivalence and wording from another version remain unconfirmed.

For a broader claim, use suitable held-out chemical series/targets and an uncertainty design with a justified sampling unit. A descriptive replay or partial score-table audit may report its available subset and missing fields without claiming a completed prospective benchmark.

The retained Vina1.2.3 1HCK/CDK2 control used 12 DUD-E actives and 36 generated decoys; only 43/48 ligands scored. With failures tied last, ROC AUC was0.737, AP0.649 and EF at5 was4.00×. Same-scored-subset comparisons used a different denominator. This one-receptor/one-seed limited-budget panel is not general screening efficacy or evidence that decoys are measured inactives.

Vina1.2.3 one-receptor/one-seed48-member DUD-E subset with43 scored and retained failures; paper metrics/assay rules are bounded readings, and HAL LIT-PCBA-v1 version equivalence remains unconfirmed.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/virtual-screening-benchmark.md)
