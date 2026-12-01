---
name: assay-interference-review
description: "Review native structural-alert matches and plan assay-interference follow-up while keeping pattern matches separate from experimental aggregation, reactivity and optical artifacts."
---

# Review assay interference and structural alerts

1. Preserve the exact chemical state, source identifier and preparation policy. Resolve salt/parent and mixture choices explicitly. Record the toolkit version and selected catalog families rather than combining unnamed filters into a single quality score.
2. Run structural-alert catalogs and retain all match descriptions. PAINS and BRENK describe different pattern collections. A match is a review flag; a catalog miss is not proof that a compound is assay-compatible.
3. Interpret flags with the actual assay: aggregation/detergent sensitivity, chemical reactivity, redox cycling, fluorescence/luminescence interference, solubility and concentration dependence. Structural patterns alone do not establish those mechanisms.
4. Review orthogonal assays and appropriate counter-screens when available. Separate their measured results from computational flags and retain unresolved evidence. Do not silently discard compounds or label them inactive from a pattern match.
5. Report catalog/version, chemical-state mapping, matched patterns, available experimental evidence and the follow-up that would distinguish a real effect from an artifact.

For a separately authorized structural-alert analysis, record actual RDKit/catalog version, named PAINS/BRENK families, chemical state and match descriptions. Require explicit single-component identity. Pattern matches leave assay interference/validity unestablished; an absent match is not safety evidence.

[Runtime, evidence and limits](../../../../references/guide-bf84d2aaa1c3b0bc.md) records what was executed.

## Applying the evidence to the requested task

Match follow-up to the proposed artifact: reporter-only controls for reporter/optical effects and compatible detergent, particle or target-concentration controls for aggregation. Preserve concentration-response evidence. A particle observation alone does not prove promiscuous inhibition, and no one diagnostic covers all PAINS mechanisms. Structural-alert readback remains useful when physical follow-up is unavailable.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/assay-interference-review.md)
