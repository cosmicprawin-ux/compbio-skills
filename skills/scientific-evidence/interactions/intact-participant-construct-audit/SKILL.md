---
name: intact-participant-construct-audit
description: "Preserve IntAct participant isoforms, processed chains, assay-specific constructs, roles, and host context when interpreting positive and negative interaction evidence."
---

Use for construct-sensitive interpretation of IntAct observations, especially isoform, mutation, fragment or tag comparisons. Request original experiment/participant annotations and a versioned sequence mapping before drawing a construct-specific conclusion.

The IntAct participant model separates the biological interactor from features on the experimental construct. Start with immutable source interaction/experiment identifiers and paper figure/table, then record accession including isoform or processed-chain extension, original sequence identifier/version, organism, experimental host, construct range, mutation, PTM and tag. Keep explicitly unknown values. Do not invent a sequence or derive residue correspondence from gene symbols.

If authors identify a particular isoform, retain it and the supporting identification; otherwise keep isoform unspecified even when a canonical accession was used for database mapping. Curator use of canonical accession without isoform evidence does not prove the tested material was canonical. Mutations and sequence ranges must map to that isoform's sequence, and processed chains require their own identifiers ([public source metadata](../../../../citations/by-skill/intact-participant-construct-audit.md); [public source metadata](../../../../citations/by-skill/intact-participant-construct-audit.md), sections 6.1.2 and 6.1.4).

Keep positive and negative observations at the tested construct/assay/context level. Positive binding by one isoform and a negative experiment for another must remain distinct; a negative construct does not establish all isoforms are negative. Annotation absence is unknown. Preserve both observations even when they share gene and paper. When features cannot be mapped, return `needs sequence/construct review` rather than projecting to canonical residue numbers.

Bait/prey belong to the experiment and do not determine in-cell regulatory direction. Experimental host species is separate from participant taxon; a human protein pair assayed in yeast must retain both. Multi-experiment papers remain multi-experiment evidence ([public source metadata](../../../../citations/by-skill/intact-participant-construct-audit.md); [public source metadata](../../../../citations/by-skill/intact-participant-construct-audit.md)).

Check export coverage before interpreting absence: MI-JSON retains binding features but excludes some annotations, interactor aliases and cross-references. A stable source identifier is preferable to a mutable short label.

Return a participant-by-experiment table with mapping status (`identified`, `unspecified`, `ambiguous`, `unmapped`), observed sign and context, sequence/construct mapping evidence and unresolved conflicts. Do not collapse to one gene-level sign or claim binding affinity from binary association evidence. Explain any aggregation explicitly.

Audit the supplied interaction participants, construct boundaries/modifications and source-to-protein mapping against exact record identities. Distinguish normalized bookkeeping from native record parsing, live resource coverage and biological interaction truth.

## Implementation scope

Select a parser or table checker that preserves the participant, construct, experiment and sequence-mapping fields above. Record its schema/version and unresolved mappings. An implementation that only checks normalized fields does not establish coverage of native IntAct annotations.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/intact-participant-construct-audit.md)
