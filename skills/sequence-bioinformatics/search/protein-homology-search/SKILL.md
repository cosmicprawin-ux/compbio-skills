---
name: protein-homology-search
description: "Run and audit a local protein sequence search with pinned query and target provenance, alignment span, coverage direction, and appropriate control sequences."
---

# Protein homology search

Read the [public source metadata](../../../../citations/by-skill/protein-homology-search.md) before applying these additions. Preserve its prior input contracts, numerical checks, rejected cases and qualified scope.

When benchmarking annotation transfer, freeze the training annotation snapshot and ontology/evidence rules. Check earliest public experimental annotation date, not just current database import date. Keep no-knowledge/limited-knowledge and GO namespaces distinct, and show full target coverage alongside any predicted-only score. Audit migrated older annotations and broad low-information labels; compare appropriate naive-frequency and homology baselines while retaining alignment/domain evidence. [DA-S01](../../../../references/guide-b96446ac0dbfc17e.md)

Consult [paper decisions and limits](../../../../references/guide-b96446ac0dbfc17e.md) before interpreting a source result as portable guidance. The new checks are source/controlled-artifact qualification, not a model, simulation, biological or clinical performance benchmark.

## Bounded revision

Bind exported field order and coordinate/identity units to the producing command. For MMseqs2 18.8cc5c tabular contracts, verify one-based inclusive endpoints and fractional fident/qcov/tcov before conversion. Compute each consumed-residue span using its own endpoints/denominator; gapped alignment length is not both residue spans. Never infer headers or percent scales from filenames.

Choose the scientific question before filtering: the archived exact105-residue fragment is a useful local sequence match even though it fails an80%-in-both-directions full-length comparison. Report its unaligned remainder and domain context; neither100% local identity nor a small E-value establishes full-protein functional equivalence. The historical80% cutoff and seven-target panel are illustrative case choices, not universal homology rules.

## Paired alignment and algorithm version boundary

Keep the archived MMseqs2 release18 export tied to its producing command and field units. If using release19 paired alignments, inspect the release20 correction: result2msa had written pairaln dummy rows as one-residue hits rather than all-gap rows. Verify paired-chain identities and gap rows before interpreting a derived MSA or downstream model input. Record algorithm choice separately when clustering/search preparation changes. [Official release20 notes](https://github.com/soedinglab/MMseqs2/releases/tag/20-ae60e).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-homology-search.md)
