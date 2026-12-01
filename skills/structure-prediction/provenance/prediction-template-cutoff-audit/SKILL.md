---
name: prediction-template-cutoff-audit
description: "Trace a retained structure template through its producing prediction run and verify its database release date against the actual cutoff."
---

# Verify a prediction template release cutoff

1. Trace the exact retained template bytes to the search that selected them. Check whether the launch ran the data pipeline, supplied inline templates, set an explicit date, or relied on the producing release's saved default.
2. Compare the retained template entries with their official initial release dates. Preserve the producing release, cutoff provenance, date boundary, source URLs, and input and output fingerprints.
3. Report the first source evidence for a reused template set. Record retained-hit eligibility and any unavailable search or database provenance explicitly.

## Additional decision checks

- For database/template/cache and release changes, read [public source metadata](../../../../citations/by-skill/prediction-template-cutoff-audit.md). Retain checkpoint training provenance, template/search cutoff, database snapshot, CPU features and output schema as distinct records.

Separate initial public release date from embedded revision dates, training cutoff and search/database snapshot. A successful retained-hit date check does not prove a complete search history when logs are missing. Return each retained hit, date source, producing cutoff provenance, eligibility and unavailable search evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/prediction-template-cutoff-audit.md)
