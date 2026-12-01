---
name: pharmacophore-fragment-screening
description: "Screen molecular structures with pinned 2D pharmacophore fingerprints and attachment-labeled BRICS fragment cores while preserving zero-feature and unlabeled-data limits."
---

# Screen pharmacophore features and fragment cores

1. Preserve source chemical identity, protonation/tautomer/stereochemistry and parent decisions before screening. Define the query and panel roles; a query included in its own panel is an identity control, not a held-out hit.
2. Pin the feature factory, families, distance bins, signature definition and toolkit. The tested Gobbi fingerprint uses topological distances. Do not interpret it as a 3D spatial pharmacophore or compare fingerprints from incompatible definitions.
3. Separate usable from zero-feature signatures. A numerical similarity convention for empty fingerprints is not evidence of a shared pharmacophore. Keep those compounds in failure/coverage accounting rather than labeling them inactive.
4. Retain BRICS attachment labels and the source atom/bond context. If screening a dummy-removed fragment core, label it explicitly as core-only containment; its matches do not enforce the original attachment environment.
5. Preserve ranked structures, query identity, feature explanations and fragment provenance. Review stereochemistry and geometry with separate appropriate tools before calling a 3D match.
6. Evaluate enrichment only with an independently defined labeled panel and a declared comparison. Similarity, containment and fragment rules do not establish affinity, activity or purchasable/synthesizable fragments.

Declare actual fingerprint/factory settings and chemical identity, guard empty or incompatible feature vectors, and preserve attachment-label/core mapping and reconstruction checks. Similarity/fragment agreement alone is not a 3D pharmacophore, activity enrichment or binding result.

## Applying the evidence to the requested task

For a requested 2D fingerprint or fragment-containment screen, return that ranking and its zero-feature coverage directly. A separate 3D task needs fixed conformers, feature/alignment definitions, spatial tolerances and suitable controls; do not require a 3D benchmark to report the supported topological calculation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pharmacophore-fragment-screening.md)
