---
name: msa-query-provenance
description: "Verify archived A3M query identity, aligned width, source database or service, and paired or unpaired roles."
---

1. Bind the alignment to the exact intended chain and frozen query sequence. Record the search tool, databases, release and pairing mode from the producing log, and hash the raw alignment.
2. For an A3M profile with an ungapped first query, verify the exact first record. Interpret lowercase insertions and insertion-column placeholders separately from uppercase match columns and deletion gaps. Check the width and coverage of the match columns.
3. Report paired and unpaired paths independently and preserve the tool-specific format when handing the alignment forward. Confirm explicit empty or omitted fields against the backend contract.

## Additional decision checks

- For search/alignment coverage and complex chain pairing, read [public source metadata](../../../../citations/by-skill/msa-query-provenance.md). For search/alignment retain database release, query identity, bidirectional coverage, domain architecture and row-selection/pairing rules.

For the archived MMseqs2 export, one terminal NUL record marker is a documented accepted case; reject an internal record boundary. Do not generalize that exception to arbitrary malformed A3M. Return exact query hash, per-source row/match-width/coverage facts and paired/unpaired roles; a short exact domain match does not establish full-length correspondence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/msa-query-provenance.md)
