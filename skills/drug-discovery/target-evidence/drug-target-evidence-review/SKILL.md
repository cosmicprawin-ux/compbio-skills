---
name: drug-target-evidence-review
description: "Review drug-target identity, target–disease evidence and tractability with source provenance; distinguish aggregate associations from causal or directional support."
---

# Review drug-target evidence

Use stable gene/protein identifiers to build an evidence dossier for a declared target and biological context. Preserve provider release/retrieval, original queries and raw responses.

1. Reconcile Ensembl, UniProt and ChEMBL identifiers, species and the intended protein/complex. Resolve isoforms, constructs and family-level assignments explicitly; a matching gene symbol alone is insufficient.
2. Collect evidence for the stated target–disease pair and distinguish genetics, perturbation, expression, pathway, literature and drug evidence. Keep association summaries separate from individual source studies. An aggregate association score is not a causal probability, a clinical-success probability or a count of independent experiments.
3. Record direction of effect when supported: target inhibition versus activation, gain/loss of function, tissue and disease context. Mark missing direction and contradictory results explicitly. Absence of returned evidence is unknown, not proof of no association.
4. Review tractability by modality and retain the source labels. A structure/pocket or known ligand supports a specific assessment; it does not by itself establish target safety, therapeutic efficacy or selectivity.
5. Report supported statements, conflicts, missing evidence and the next discriminating experiment. Do not promote a target from the provider aggregate alone.

## Reusable checks

Inspect actual Open Targets/UniProt/ChEMBL fields and preserve resource-qualified identity crosswalks and target granularity. Check required source-score entries for missing/duplicate identities under the declared schema. Those shape checks cannot adjudicate studies or reconcile conflicting biological conclusions.

[Evidence interpretation and runtime](../../../../references/guide-de89e39a42f27f58.md) explains retrieval, identity grain, sources and the tested boundary.

## Applying the evidence to the requested task

For chemical-probe interpretation, compare the used concentration with primary and off-target potency, cellular target engagement, inactive related and active unrelated controls, and material source/purity. Missing controls are evidence gaps rather than automatic probe rejection.

For resistance/sensitivity mutations, establish mutant abundance/function and the affected process before interpreting rescue; distinguish catalytic inhibition from disruption of an interaction. The LSD1 example is a mechanistic alternative, not a universal resistance rule.

An identity crosswalk or bounded provider readback is a valid requested result. Reserve causal, directional and therapeutic conclusions for the matching source studies and controls.

## Release-sensitive applicability review (2026-11-29)

When using Open Targets26.09-era clinical evidence, retain the source clinical report, drug-disease indication, stage vocabulary, source/mapping date and extraction pipeline. Mira aggregates reports across sources, and its newer processing includes LLM-assisted extraction from free text; those aggregated or extracted records are not independent confirmations of the same event.

A maximum stage for a drug is not approval for every disease, population or jurisdiction. Trace a claimed approval or trial outcome to its primary record/label and matching indication. Keep an earlier frozen release reproducible rather than silently refreshing its labels.

Sources: [official source 1](https://blog.opentargets.org/open-targets-platform-26-09-has-been-released/) · [official source 2](https://blog.opentargets.org/introducing-open-targets-mira/)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/drug-target-evidence-review.md)
