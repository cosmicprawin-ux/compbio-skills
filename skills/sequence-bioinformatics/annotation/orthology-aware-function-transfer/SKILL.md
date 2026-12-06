---
name: orthology-aware-function-transfer
description: "Assess protein function transfer using evolutionary relationship evidence, domain architecture, source annotation provenance, ontology specificity and species context while preserving valid partial annotations and conflicts."
---

# Transfer function with explicit evidence

Use when a homolog, orthology resource, domain annotation or source label is proposed as evidence for a target protein's function.

Return a supported inference, a broader partial annotation or an unresolved decision; orthology is an evolutionary relationship, not an experimental functional result.

1. Identify the target protein sequence, accession/isoform, taxon and construct.
   For every donor, retain its own sequence/version, taxon, source annotation date/release, term or activity, evidence code, publication/reference, qualifiers and scope.
   Check the actual donor evidence rather than trusting a protein name or automatically propagated label.
   UniRef cluster membership and a representative's annotation do not establish that every member has the same exact function.

Use [sequence provenance](../../databases/uniref-sequence-provenance/SKILL.md) if donor identity or clustering is ambiguous.
2. Audit the alignment and [domain architecture](../protein-domain-profile-annotation/SKILL.md) before choosing annotation specificity.
   Record local/whole-protein spans, coverage in both directions, functional determinants, missing domains and copy/order changes.
   A shared domain may support a domain-level property without supporting a complete catalytic substrate assignment or the other protein's biological process.
   The [existing homology procedure](../../search/protein-homology-search/SKILL.md) preserves the 105-aa exact local-match case; local identity alone cannot supply full-protein functional equivalence.
3. Record how evolutionary relationships were inferred: source/version, sampled species, gene/protein mapping, one-to-one versus one-to-many/many-to-many, and available gene-tree/species-tree reconciliation or synteny support.
   Orthologs arise through speciation; paralogs through duplication and can occur across species.
   Reciprocal best hits are a heuristic, not proof of orthology: differential duplicate loss, incomplete proteomes, ties and divergent copies can mislead.

For duplication-rich or conflicting cases, retain competing relationships and seek appropriate phylogenetic/context evidence rather than force one donor.
4. Evaluate donors jointly. Orthology can help organize evidence but is no guarantee of identical activity, substrate, expression or process; paralogs are not automatically unusable.
   Consider well-supported paralog evidence at its justified specificity, flag specialization or gain/loss, and compare conflicting donor functions.
   Do not choose an ortholog-only donor rule merely because of this skill's name.
   Primary comparisons support caution about excluding paralogs, not a universal best donor algorithm. [Conditional branches and examples](../../../../references/guide-cf3811ba68931d90.md).
5. Match the proposed label to its evidence and taxonomic/cellular context. Separate molecular function, biological process and cellular component.
   Respect annotation qualifiers, explicit negative evidence and source-specific scope; do not erase a conflict by voting duplicated database annotations.
   Resolve ontology identifiers against the chosen ontology release; preserve obsolete/replaced-term handling and relationship semantics.

Choose a justified broader term when the evidence cannot support the proposed specificity, or leave exact function unresolved.

A broad inference must still have positive support; absence of an annotation is not evidence of absence.
6. Report a row for each proposed transferred claim: target, donor(s), term/activity and namespace, support/refutation, relationship and architecture evidence, evidence origin, inference type, confidence rationale and unresolved conflicts.
   Keep observed donor experiments distinct from computational target inference.
   In GO, ISO/ISS/ISM and IEA describe different evidence/curation paths; a matching domain does not authorize assigning an experimental code to the target or claiming official curated ISO status.

Withhold exact function when unresolved while returning valid family/domain/local findings.

Only when evaluating transfer accuracy: freeze sequence/annotation/ontology releases and the earliest public experimental-label dates; separate duplicate/near-related evidence and held-out data as the design requires.

Report performance across all eligible targets and predicted targets, abstention/coverage, namespace and label specificity, with relevant naive-frequency and homology baselines.

The inherited CAFA source supports these evaluation distinctions; no benchmark or label transfer is run by this documentation.

[Decision branches](../../../../references/guide-cf3811ba68931d90.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/orthology-aware-function-transfer.md)
