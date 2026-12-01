<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Choose split gates from the scientific claim

Define the actual task-example key: for example normalized variant sequence plus assay/condition, with the source measurement and replicate lineage retained. The wild-type parent ID alone is not a variant-example identity. Exact repeated records and replicate derivatives cannot become independent train/test evidence by receiving different row IDs. Deduplicate appropriate task examples; do not merge incompatible conditions.

| Declared deployment/generalization | Gate to justify and enforce |
|---|---|
| New variants of a known parent, assayed under a specified protocol | Separate eligible variant/task examples and independent measurement units. Sharing the declared parent is intentional. Assess position/mutation/assay shift if that is the stated claim. |
| New examples within known families | Separate the task observations and independent sample/replicate groups. Family sharing is permitted; report within-family scope and clustered uncertainty where needed. |
| Unseen parents/scaffolds | Add parent/scaffold disjointness to task-observation and replicate gates. |
| Unseen families or declared homology separation | Add family or measured sequence-similarity separation appropriate to the claim; group IDs alone do not establish homology separation. |

These are task illustrations, not automatic evidence of independence. Shared structure, patient, assay batch or experimental lineage can still create dependence and require a different independent unit or gate. State the deployment population and why the chosen units answer that question. Choosing fewer gates does not authorize a broader generalization claim.

For each declared split gate, build explicit task-observation and independent-unit key sets. Reject missing/blank required keys and duplicates or cross-role overlap prohibited by that gate. Add sequence, parent/scaffold, family or study keys only when required by the stated generalization claim; unrequested family separation is not a condition of within-parent evaluation. Report exact conflicting keys and unresolved lineage. Disjoint supplied group IDs cannot establish biological homology separation. No split-checking API is bundled.
