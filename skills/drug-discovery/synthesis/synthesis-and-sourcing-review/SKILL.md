---
name: synthesis-and-sourcing-review
description: "Review small-molecule synthesis proposals and sourcing evidence while separating heuristic scores, bounded route searches, stock snapshots and laboratory-supported routes."
---

# Review synthesis and sourcing evidence

Use after chemical-identity curation and before a candidate is labeled practically obtainable. Reuse [reaction-retrosynthesis-checks](../reaction-retrosynthesis-checks/SKILL.md) for its restricted graph checks. This skill adds route/stock interpretation, not broader reaction chemistry execution.

1. Fix the intended target identity: stereochemistry, isotope, salt/parent relationship and protonation convention; preserve submitted representation and normalized identity separately. An undefined stereocenter or wrong purchased form blocks an exact-target conclusion even when parent connectivity matches.
2. Classify evidence independently: heuristic accessibility score; proposed one-step reaction; multistep route found; stock membership; vendor listing; laboratory synthesis record. Preserve multiple tiers per candidate. Never turn an SA score or planner flag into a synthesis-success probability.
3. For a search, record tool/version, algorithm, expansion/filter policy and template/model identities, configuration hash, stock/query type and snapshot, budget, termination and target exclusion settings. A custom criterion stock need not represent vendor availability. Report an actual tool failure as error, not no-route.
4. Inspect the actual retained route graph and precursor identities, not just its top score or summary flag. In AiZynthFinder4.4.1, is_solved describes the top-ranked route or routes under the configured scorer/objectives; multiple top items may be serialized as a pipe-delimited value rather than one boolean. Inspect the actual value and route ranking. number_of_solved_routes and retained trees answer different questions. A solved count with no preserved route is summary-only evidence.
5. For no solved route, report no-route-within-recorded-budget. It does not establish impossibility. Compare planners/candidates only after documenting differences in stock, target states, policies and budget; do not import a paper's solve rate into this set.
6. Review the proposed transformations and missing chemical evidence: atom/element correspondence, stereochemical changes, selectivity, protection strategy, conditions, precedent, yield and material scale. Mark unprovided information unknown. A scored route remains a proposal until corresponding experimental evidence is supplied; a chemist must assess practical feasibility.
7. For sourcing, preserve database/catalog ID, supplier/product code, exact chemical form and information date. Distinguish in-stock, make-on-demand, merely listed and unknown. Recheck at the supplier when needed; historical listings and aggregate price estimates do not establish present supply, purity, delivery or final price. Do not place orders or contact suppliers from an evidence-review request.
8. Compare options using declared priorities: evidence strength, step/branch burden, material availability, uncertainty and project constraints. A shortest or cheapest predicted route need not be the most reliable. Return alternatives and a cheapest useful next information check rather than hiding unknowns in a score.

Return a table: candidate identity; synthesis evidence tier and references; route/search status and budget; stock versus sourcing status/date; missing chemical evidence; disposition (reviewable proposal, needs evidence, identity-blocked or search-error); next check. Reviewable is not experimentally validated.

[Workflow and cases](../../../../references/guide-99eb15d36a619bef.md) · [public source metadata](../../../../citations/by-skill/synthesis-and-sourcing-review.md) · [public source metadata](../../../../citations/by-skill/synthesis-and-sourcing-review.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/synthesis-and-sourcing-review.md)
