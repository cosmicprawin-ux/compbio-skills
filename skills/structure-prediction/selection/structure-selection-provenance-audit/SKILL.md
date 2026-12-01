---
name: structure-selection-provenance-audit
description: "Audit frozen within-method representative selection, source identities and selection sensitivity before interpreting structure comparisons."
---

# Audit structure selection before reference comparison

Freeze the construct/state/sample universe and selection rule before inspecting experimental-match metrics. Bind each selected coordinate hash to its source and representative copy; retain author/sequence mapping, ligand composition and native confidence sidecars.

Treat within-tool confidence ranking and ensemble centrality as different procedures. For native-rank selection inspect all candidates in that method/state group. For centrality preserve feature scaling, eligibility flags and stored selection costs. Name whether distances were recomputed or only previously calculated costs were replayed.

Keep a flagged primary and any declared secondary alternative distinct. Report scaffold/global/local fits and reference-state choices separately. A central generated sample is not an equilibrium population estimate; common chain length does not establish identity, and selecting the lowest inspected experimental RMSD changes the evaluation design.

## Helper and output

Validate supplied candidate identities and the declared confidence/centrality/oracle ranking separately. Do not infer scores, atom maps or experimental accuracy from a consistent selection receipt. No ranking or structure-confidence engine is supplied.

## Related methods and tested scope

[structure-confidence-pairing](../../confidence/structure-confidence-pairing/SKILL.md), [prediction-output-review](../../confidence/prediction-output-review/SKILL.md), [structure-figure-provenance](../../../visualization/figures/structure-figure-provenance/SKILL.md).

## Practical contract and result

a separately chosen implementation validates source identity/hash and declared group coverage; it does not compute confidence, pairwise distances, atom maps or experimental accuracy. For the retained audit, 72 primaries comprise 63 native-confidence and 9 centrality selections with 144 matched source/representative hashes. The nine centrality choices replay stored eligible costs rather than recomputing distances. Return the frozen candidate universe, selection mode/cost/eligibility, primary and secondary identities, and sensitivity/fit definitions before interpreting experimental comparisons.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/structure-selection-provenance-audit.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/structure-selection-provenance-audit.md)
