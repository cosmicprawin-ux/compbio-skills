---
name: protein-domain-profile-annotation
description: "Interpret protein profile and domain matches with model-specific thresholds, separate sequence and model coordinates, partial coverage, repeats and competing architectures before assigning a bounded annotation."
---

# Interpret a protein domain/profile result

Use for existing protein profile-search or InterPro results, including fragment and multidomain proteins. Match interpretation is distinct from exact function assignment.

1. Bind the protein accession, isoform/construct, species, sequence length and sequence hash to the searched bytes.
   Pin search program/version, model database/release, model accession/version, entry type and threshold policy. A Pfam family, domain, repeat or motif is not interchangeable with a full-length protein function.
   If identity is uncertain, use the existing [UniRef provenance skill](../../databases/uniref-sequence-provenance/SKILL.md).
2. Read both the overall sequence/profile score and each domain score. The full-sequence E-value includes the comparison's domains.
   A domain's conditional E-value uses the smaller space of targets already passing reporting; its independent E-value tests the domain envelope against the entire target database.
   A low conditional value alone is not independent full-database support.
   E-values are expected chance-hit counts under the model, not probabilities of exact function or directly comparable across differently sized searches.
3. Prefer the released model's curated sequence and domain gathering thresholds when applying that database's membership rule and when those annotations exist.
   Record both GA values and whether they were actually used. Otherwise justify an explicit task-specific policy; do not substitute a universal E-value, identity or bit-score cutoff.
   Reporting and inclusion thresholds have different roles.
   A reported hit is not necessarily an included hit. [Threshold and architecture branches](../../../../references/guide-f2a056483df58fb4.md).
4. Separate the protein alignment interval, protein envelope interval and model consensus interval, all with their coordinate units.
   For protein HMMER 3.4, endpoints are one-based inclusive: sequence span is ali_to−ali_from+1; model span is hmm_to−hmm_from+1. Divide by the matching sequence length or model length, respectively.
   Envelope extent describes positional uncertainty and may exceed the alignment.
   Neither span is a gapped alignment-column count, identity or exact-function confidence.

Use the [portable intake contract](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/scientific-workflows/sequence-analysis/profile-search-result-intake/SKILL.md) to identify the sequence/model sides correctly for hmmscan versus hmmsearch.
5. Order retained matches on the protein; inspect missing model ends, construct ends, long unaligned regions, domain order/copy number, overlaps and alternative assignments.
   A near-complete model match on a long multidomain protein can be valid despite low whole-protein coverage.
   A truncated model match can still support a partial family/domain candidate; report the missing portion and uncertainty rather than discarding it or completing its function by assumption.
6. Retain raw overlapping hits. Related clan models can offer alternative descriptions of the same region; they are not independent confirmations or automatically separate domains.
   Distinguish nested/compatible annotations from unresolved competition using the producer's release-specific processing and the sequence intervals. Do not invent a universal overlap-deletion rule.
   Inspect composition bias and repeat multiplicity; repeated weak matches can raise a sequence score, while curated repeat models may deliberately use different sequence/domain thresholds.
7. Return an ordered architecture table with protein and model intervals, both coverage denominators, scores/E-values, threshold decisions, source/model versions and retained alternatives.
   State the strongest supported family/domain annotation and its limits.
   For a specific activity, substrate, process, localization or organismal role, hand off the architecture and evidence to [function transfer](../orthology-aware-function-transfer/SKILL.md); the profile hit itself does not prove them.

A no-reported-hit outcome means no hit under this database/method/policy, not absence of a domain or function.

[Source decisions and scoped examples](../../../../references/guide-f2a056483df58fb4.md).

## Release-sensitive applicability review (2026-11-29)

InterProScan6 is a Nextflow-based replacement for the version5 workflow, not a drop-in relabeling of an old shell command.

Pin the workflow revision and InterPro/member-database release separately; the documented --interpro latest default is a moving input.

Review the chosen Nextflow/container/runtime requirements and approved data/cache directory before any execution, because the workflow can fetch data on demand.

For known sequences, Matches API reuse may avoid recomputation, but retain the exact sequence and database-release identity.

Keep InterPro-N predictions distinct from experimental evidence and from member-signature matches.

Preserve version5 results as release-bound historical annotations; this documentary review does not qualify a new native run.

Sources: [official source 1](https://www.ebi.ac.uk/about/news/updates-from-data-resources/interpro-110-0-and-interproscan-6-a-re-engineered-pipeline-and-ai-ready-access-to-the-protein-universe/) · [official source 2](https://raw.githubusercontent.com/ebi-pf-team/interproscan6/ef6b797a64b630f0ebbc4632673c048caacb4ab7/README.md)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-domain-profile-annotation.md)
