<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Decisions and handoffs

- A candidate with low heuristic SA but no route record: retain the heuristic as such; do not claim obtainable. A bounded route search or catalog identity check is the next information request, not an automatic expensive run.
- A planner stops with zero solved routes at its time limit: no-route-within-budget, not unsynthesizable. Missing logs or an exception instead warrant incomplete/error.
- Top route is_solved=false but number_of_solved_routes>0: inspect trees/ranking. This can mean a lower-ranked route was solved, not a corrupt result.
- Stock uses a custom heavy-atom-count query: route completion means the configured criterion is satisfied, not that all leaves can be purchased.
- A 2023 catalog lists a parent while the requested stereoisomer/salt is undefined: preserve parent-match only and block exact-source confirmation. Do not invent a maximum listing age; the acceptable freshness depends on the downstream decision.
- Two syntheses share an intermediate: consider convergence, compound identity and total material assumptions. Do not equate the total number of transformations with longest linear sequence, elapsed lab time or measured yield.

Portable intake is [synthesis-route-record-intake](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/drug-discovery/synthesis-route-record-intake/SKILL.md). Site-specific scheduling, environments and network policy live outside this scientific skill. No chemistry engine, retrosynthesis model or supplier integration was executed for this documentary release.
