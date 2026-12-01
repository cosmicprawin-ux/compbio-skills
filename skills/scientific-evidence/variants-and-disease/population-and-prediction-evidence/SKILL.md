---
name: population-and-prediction-evidence
description: "Separate population frequencies, constraint, computed variant scores and expression associations from disease assertion labels."
---

# Population And Prediction Evidence

Use for annotation or evaluation involving gnomAD, AlphaMissense, dbNSFP, VEP, GTEx or Human Protein Atlas. Assign each field an evidence role before combining it: observed allele frequency, gene/transcript constraint, reference consequence, computed score, expression measurement or genotype-expression association.

For gnomAD retain dataset/release, assembly, sample subset, genetic ancestry grouping, allele count/number, coverage/callability and filters. Rare or absent variants are not automatically pathogenic; frequency interpretation depends on ascertainment, ancestry, phenotype prevalence, inheritance and penetrance. Gene constraint is not a condition-specific variant classification. Population databases aggregate ascertained cohorts and can contain recessive, low-penetrance or later-onset pathogenic variants; do not relabel all population variants as clinically benign controls. The saved current changelog distinguishes the v4.1.2 rank/bin correction from unchanged frequency data; do not indiscriminately relabel all annotations as one version.

AlphaMissense provides computed missense scores; preserve transcript/protein identifiers, reference/alternate amino acid, position and declared release. Its official implementation README states trained weights are not provided and the implementation is reference code, so do not promise turnkey new model inference. A high score is not proof of pathogenicity or a measured stability change. Preserve ambiguous/missing predictions.

dbNSFP aggregates multiple algorithms, conservation, population and disease annotations; its August 2026 page ties the current generation to GENCODE50/Ensembl116. Record the actual release and column-specific definitions. Scores in an aggregator can share training data and inputs; agreement is not independent replication. Do not treat rank scores, raw scores and binary predictions as interchangeable or combine them as independent clinical evidence.

VEP consequence depends on assembly, allele normalization and transcript/reference release. A predicted consequence is not experimental function. GTEx expression/eQTL and HPA RNA/protein/antibody/other assays require tissue, technology and sample context. RNA abundance, detected protein, subcellular localization and eQTL association are different endpoints. Expression and disease association do not establish drug-target mechanism or causality.

For benchmarks, document whether model training used ClinVar/HGMD/population annotations or homologous variants that overlap evaluation. Avoid circular validation of a predictor against a label partly derived from it. Return one role-labeled table with measurement units, score scale/direction, release/assembly and provenance; leave disease classification to explicit curated assertions and appropriate evidence frameworks.

Read [public source metadata](../../../../citations/by-skill/population-and-prediction-evidence.md) for saved-document identifiers, claims, locators and coverage gaps relevant to this workflow. Documents can be archived without being fully read; the citation map identifies the selected passages actually used. Resource rights and documented APIs are snapshots, not live service tests. Use only free public access permitted for the current task.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/population-and-prediction-evidence.md)
