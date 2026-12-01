---
name: md-backend-qualification-review
description: "Review fixed-input backend and physical-validity evidence without collapsing static and ensemble gates."
---

# Review native backend qualification gates

Require identical physical inputs before comparing backends: coordinates, topology, lambda, box, integration policy and exact resolved TPR identities. Record precision, thread/rank count, PME/short-range placement and any diagnostic overrides separately. An output-only derivative still needs its own retained identity and explanation.

Read native return codes, logs and numerical outputs separately. Check the actual arrays/scalars for finiteness; legitimate configuration text such as an unused infinite dielectric parameter requires contextual interpretation. Compare the declared components and units under the existing acceptance policy.

Evaluate every required state/repeat. Report which comparisons pass and fail; a majority pass cannot release an all-state gate. A discrepancy supports a bounded diagnostic question, not an automatic explanation as roundoff or permission to loosen tolerances. Keep scientific settings and successful preparation intact.

## Helper and output

Apply the relative-potential comparison criteria above to each declared system/repeat under matching state and units. Preserve missing systems, changed identities and failed tolerances. Select a compatible numerical implementation separately.

## Additional interpretation

Retain identical-input, finite-output, every-state/every-repeat, explicit-unit and unchanged-tolerance controls. Preserve the historical rejected qualification: native exit success cannot erase failed comparisons.

Before explaining cross-engine differences, distinguish a common-snapshot energy/decomposition comparison from a trajectory/ensemble comparison. Pin rigid geometry, units, cutoff and long-range corrections; static agreement is evidence about that fixed evaluation, excluding integration and sampling (MC-B02).

For physical-sampling claims, request kinetic-energy distributions and relevant subset equipartition, stating which configurational ensemble condition is checked. Correct mean temperature or a compensating whole-system total can hide component errors (MC-B01). Missing physical diagnostics leave that gate unassessed even if static comparisons pass. Model accuracy and sampling adequacy remain separate.

Return input equivalence, static comparisons, physical diagnostics and scientific claim scope with separate pass/fail/unassessed states. No paper establishes a universal hardware tolerance.

[Source-located decisions](../../../../references/guide-0895ce7c839e8cdb.md) · [public source metadata](../../../../citations/by-skill/md-backend-qualification-review.md)

Source materials and tools retain their own rights.

For a numerical comparison, supply the complete expected system/repeat set, matching state identities, units and an explicit tolerance. Return each comparison and every missing or failed case. Resolve the actual callable or command from the separately selected implementation and record its version. Keep caller-supplied coverage and tolerance with the result.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-backend-qualification-review.md)
