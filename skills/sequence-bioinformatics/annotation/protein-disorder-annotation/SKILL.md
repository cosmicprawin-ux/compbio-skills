---
name: protein-disorder-annotation
description: "Project experimental disorder evidence onto a pinned reference and separate structural context and coverage."
---

# Review protein disorder annotations

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Pin the canonical accession, isoform or construct sequence, evidence source and release. Verify the full sequence or a documented alignment before projecting inclusive residue intervals. Retain evidence terms, literature references and experimental conditions.
2. Keep curated structural-state, transition and function annotations distinct. If using a predictor, preserve its version, scoring threshold and scope separately. Retain conflicts and context differences, including binding-induced order.
3. Map structure coverage to the exact construct. Distinguish observed coordinates, unobserved positions inside the construct and residues outside the construct. Coordinate gaps alone cannot establish disorder, and bound coordinates can coexist with experimental evidence for disorder in another state.
4. Report overlapping evidence and unmatched intervals explicitly. Keep both numbering systems and the traceable mapping receipt.

[DisProt annotation conventions](https://doi.org/10.1002/cpz1.484)

## Additional decision checks

- For annotation and variant batch validation, read [public source metadata](../../../../citations/by-skill/protein-disorder-annotation.md). Keep accession/isoform/release, reference allele, annotation evidence and coordinate mapping in every batch row.

These checks preserve the original native/evidence scope.

## Practical result and retained limits

The retained p27 control matches DisProt DP00018 and UniProt P46527 at 198 residues. Bound 1JSU chain C spans canonical 23-106, with 69 observed, 15 unobserved within construct and 114 positions outside it. Keep these three coverage categories separate. Bound coordinates in the curated disorder-to-order interval do not erase experimental disorder evidence in another state. Return both numbering systems, inclusive interval mapping, evidence terms/conditions and unmapped/conflicting regions.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-disorder-annotation.md)
