---
name: prediction-template-provenance
description: "Verify template accession, chain, date evidence and query-to-template residue mapping for archived prediction inputs."
---

# Audit structure-prediction template mappings

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Bind the template bytes and their original accession, model and chain. Read the polymer sequence table independently of missing coordinates. Record hashes and the indexing conventions before checking mappings.
2. Verify explicit chain identity, paired mapping lengths, position bounds and ordering for the backend. Assess the coverage of the query and preserve missing positions or ambiguities.
3. Record the release-date policy and actual checked source. A revision date embedded in a derived mmCIF records provenance and may differ from the database release evidence needed for a cutoff.

## Practical contract and result

The retained four embedded single-chain templates covered 528–530 of 557 query positions and rejected mismatched, duplicate and out-of-range index maps. Those counts are illustrative case-specific, not acceptance thresholds. Return template bytes/accession/model/chain, independent polymer sequence and coordinate coverage, paired query-template map with backend index convention, and the source/date evidence actually checked. A derived mmCIF revision date cannot silently replace the database-release date required by a cutoff policy.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/prediction-template-provenance.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/prediction-template-provenance.md)
