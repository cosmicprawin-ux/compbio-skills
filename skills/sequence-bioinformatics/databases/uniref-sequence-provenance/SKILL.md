---
name: uniref-sequence-provenance
description: "Verify whether a UniProtKB accession is the representative of a UniRef cluster and reconcile its canonical and representative FASTA sequences."
---

1. Record the UniProtKB accession, cluster resolution, exact cluster ID, and release. Read the representative metadata and confirm the accession and entry name independently of the suffix in the cluster ID. For a non-representative case, use the membership list and obtain the member's own sequence.
2. Parse the canonical and representative FASTAs as separate records. Compare the header identities and sequences with the cluster metadata. Check the length and the provided checksum. Keep the canonical isoform and reported release with downstream outputs.
3. When a sequence matches but the accession differs, report the identity ambiguity and obtain membership evidence. For UniRef90 or UniRef50 membership, report that membership alone does not establish exact sequence identity. UniRef100 also merges identical sequences and subfragments, so its membership does not guarantee that the complete member sequence equals the representative; compare actual lengths and sequence bytes.

## Additional decision checks

- For large and heterogeneous fasta collections, read [public source metadata](../../../../citations/by-skill/uniref-sequence-provenance.md). Stream input records with stable source IDs and raw hashes; declare how duplicate IDs, duplicate sequences, gaps and ambiguous symbols are handled for the target tool.

Return representative and canonical identity/sequence comparisons with cluster resolution, membership and release evidence. Preserve the scoped P00918 UniRef100 result separately from UniRef90/50 membership; equal sequence bytes do not establish the same accession.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/uniref-sequence-provenance.md)
