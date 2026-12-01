---
name: genetic-target-evidence
description: "Interpret GWAS fine-mapping, colocalisation and Gentropy locus-to-gene evidence while preserving ancestry, allele alignment, LD, model assumptions and locus independence."
---

# Genetic evidence for target prioritization

Use to organize evidence linking a human genetic association to a variant, molecular trait, gene and disease. Gentropy provides data processing and statistical components; locus-to-gene models prioritize genes; colocalisation compares competing causal-signal hypotheses. These are distinct evidence layers and are not experimental confirmations of a drug target.

## Required inputs

Require study/phenotype definition, ancestry, sample sizes and case fraction where needed, genome build, variant coordinates and alleles, effect/SE or a justified supported summary-statistic format, allele frequency and QC. For LD-aware analysis require compatible ancestry/reference/build and variant ordering. Require locus definition, conditional-signal handling, molecular-trait assay/tissue, sample overlap, source release and fine-mapping provenance. No bulk summary statistics or genotype data are collected here.

## Workflow

1. Define the question and evidence levels: trait association, credible-set membership, shared signal, gene prioritization, biological mechanism and drug directionality. Count independent loci/signals rather than many correlated SNPs or duplicate studies. Keep discovery/replication and shared cohorts separate.
2. Harmonize build, alleles, strand, variant identifiers and reference panels. Resolve ambiguous/palindromic variants only with appropriate frequency/reference evidence, or flag/exclude. Missing/whitespace metadata cannot prove alignment. Reject boolean/nonfinite effects, impossible frequencies/posteriors and missing required uncertainty or sample-size fields.
3. Inspect locus coverage, imputation, association strength, fine-mapping method and LD compatibility. Preserve multi-signal structure. A lead variant is not automatically the causal variant, and the nearest gene is not necessarily the effector gene.
4. State the colocalisation model. The original single-causal-variant coloc framework compares H0/H1/H2/H3/H4: no association, association with either trait alone, both with distinct causal variants, and a shared variant. Report all posterior hypotheses, priors, variant overlap and sensitivity. A high H4/(H3+H4) is unpersuasive when H3+H4 is tiny; low power must remain distinct from evidence against a shared signal. Multi-signal analyses require a compatible method and conditional/fine-mapped inputs.
5. Keep molecular-trait assay level explicit: an eQTL, sQTL, pQTL and chromatin association are different evidence. Tissue context, ancestry mismatch, LD mismatch, pleiotropy and sample overlap can change interpretation. Colocalisation does not itself establish mediation, intervention direction or a unique causal gene.
6. For L2G record the model/release, feature lineage, training labels and availability of candidate genes. Keep model scores separate from gold-standard labels and independent validation. A 2021 L2G paper documents that method/data version; it does not certify current Gentropy outputs or universal calibration. Do not count L2G and its own colocalisation/distance inputs as independent confirmations.
7. Produce a locus-level evidence matrix with contradictory/missing evidence, alternative genes, inference assumptions and next experimental checks. Therapeutic direction, dose and safety require additional relevant evidence; no recommendation follows from a score alone.

## Outputs and checks

Return harmonization/QC records, fine-mapping and colocalisation summaries, locus-to-gene scores with version and feature lineage, independent-locus counts and unresolved questions. Small checks validate posterior arithmetic, H3/H4 retention and metadata guards. They do not run Gentropy, Spark, fine-mapping or coloc on actual genetic data and do not validate a causal target.

## Boundaries

Do not present associations, shared signals or model-prioritized genes as proven mechanisms. Unknown ancestry/build/alleles/LD/tissue are blocking inputs for the affected inference. Genetic support alone does not establish clinical efficacy, safety or dosing.

## Saved references

- [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md).
- [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md).
- [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md).
- [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md).

Source-derived claims and exact passage locators are in [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md). Implementation interpretation is separated in [public source metadata](../../../../citations/by-skill/genetic-target-evidence.md). The [execution profile](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/cellular-system-controls/SKILL.md) documents the limited checks.

## Assay-specific evidence interpretation

- **SD-20** — Define the pharmacological mechanism, tissue and perturbation direction; check proxy specificity/pleiotropy and lifelong-versus-acute effects before translating MR to a drug claim. The review identifies validity pitfalls; it does not perform MR, establish causal mediation or calibrate a treatment effect.
- **SD-21** — Preserve target-indication/trait matching, evidence source, gene assignment and development-stage definition before quoting aggregate relative success. Results are retrospective and depend on cohort, evidence source, indication similarity and therapy area; they do not guarantee efficacy, safety or intervention direction.

The source-derived additions retain their original limits in [paper decisions](../../../../references/guide-d7fcf8b9ea48b522.md). Existing controls do not reproduce paper experiments or establish biological accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/genetic-target-evidence.md)
