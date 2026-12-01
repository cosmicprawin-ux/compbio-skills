---
name: protein-fasta-batch-curation
description: "Build a provenance-preserving protein FASTA batch and detect missing, duplicate or unsupported records before downstream use."
---

# Curate a batch of protein FASTA records

1. Record the intended accession, isoform or PDB chain and the source release when available. Preserve each original header and file hash. Use an explicit source-to-record manifest when the identifiers come from multiple databases.
2. Parse every record, check unique IDs and verify each sequence against its expected identifier and alphabet for the intended tool. Keep duplicate sequences with distinct biological identities traceable. Resolve ambiguous symbols or identifier collisions explicitly.
3. Write a new batch, reopen it, and verify record count, order, lengths, normalized sequence digests and source lineage. Attach the batch manifest for later embedding or structural analysis.

## Additional decision checks

- For large and heterogeneous fasta collections, read [public source metadata](../../../../citations/by-skill/protein-fasta-batch-curation.md). Stream input records with stable source IDs and raw hashes; declare how duplicate IDs, duplicate sequences, gaps and ambiguous symbols are handled for the target tool.
- For scientific python data contracts, read [public source metadata](../../../../citations/by-skill/protein-fasta-batch-curation.md). Define column/array schemas, stable keys, numeric types, missing-value markers and units before transformations.

Stream heterogeneous collections when needed while preserving source order, original/rejected records and the declared policy for gaps or ambiguous symbols. A duplicate sequence may have a distinct biological identity; duplicate record IDs and sequence deduplication are different decisions. Return the curated FASTA, source-to-record manifest and readback facts without extending the three canonical public-record illustrative case into a universal alphabet restriction.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-fasta-batch-curation.md)
