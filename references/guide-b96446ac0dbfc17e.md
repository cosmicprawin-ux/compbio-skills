<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located decision records

Locally authored paraphrases from selected full-text passages; full papers and supplements were not comprehensively appraised. No paper result is represented as newly reproduced.

## DA-S01 — Functional-transfer evaluation needs time-correct labels and an explicit coverage denominator.

Source: The CAFA challenge reports improved protein function prediction and new functional annotations for hundreds of genes through experimental screens; DOI 10.1186/s13059-019-1835-8.

Decision: When benchmarking annotation transfer, freeze the training annotation snapshot and ontology/evidence rules. Check earliest public experimental annotation date, not just current database import date. Keep no-knowledge/limited-knowledge and GO namespaces distinct, and show full target coverage alongside any predicted-only score.

Diagnostic: Audit migrated older annotations and broad low-information labels; compare appropriate naive-frequency and homology baselines while retaining alignment/domain evidence.

Failure: Counting an old public label imported after cutoff as new blind evidence, or claiming a high predicted-only score covers all targets.

Limit: CAFA3 is a historical benchmark and cannot supply current model rankings. A phenotype-screen association may reflect pleiotropy; homology or annotation alone does not establish a direct mechanism. Inaccessible sequence-function is not used as evidence.
