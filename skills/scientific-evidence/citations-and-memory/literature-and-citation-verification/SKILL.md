---
name: literature-and-citation-verification
description: "Verify DOIs, PMIDs, authors, publication years, retraction status and claim-to-source entailment using free public OpenAlex, PubMed and CrossRef APIs."
---

# Literature Search and Citation Verification

Verify bibliographic metadata, check retraction and preprint status, and audit whether a cited paper actually supports a specific scientific claim using free public APIs (`CrossRef`, `OpenAlex`, `PubMed`, `Europe PMC`).

## Decision Procedure & Commands

1. **Never trust memory-generated DOIs, PMIDs, or author lists:** Resolve every citation programmatically against free public registries (`api.crossref.org`, `api.openalex.org`, `eutils.ncbi.nlm.nih.gov`, `www.ebi.ac.uk/europepmc`)—all require zero paid API keys (include a polite contact header or `tool=` parameter per API etiquette).
2. **Verify DOI metadata, retraction flags, and preprint-vs-peer-reviewed status:**

```python
import urllib.request, json

def verify_doi_crossref(doi: str) -> dict:
    url = f"https://api.crossref.org/works/{urllib.request.quote(doi, safe='/')}"
    req = urllib.request.Request(url, headers={"User-Agent": "compbio-citation-check/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        msg = json.loads(r.read().decode())["message"]
    authors = [f"{a.get('family', '')} {a.get('given', '')}".strip() for a in msg.get("author", [])[:3]]
    updates = [u.get("type") for u in msg.get("update-to", [])]
    return {"doi": msg.get("DOI"), "title": (msg.get("title") or [""])[0],
            "year": (msg.get("issued", {}).get("date-parts") or [[None]])[0][0],
            "type": msg.get("type"), "authors_top3": authors, "updates": updates}

# OpenAlex free check (also exposes is_retracted, primary_location, cited_by_count):
# https://api.openalex.org/works/https://doi.org/<DOI>
```

3. **Separate bibliographic existence from claim entailment:** A valid DOI only proves the paper exists. Read the actual abstract or open-access full text (e.g., Europe PMC OA XML) and classify every manuscript claim as **supported** (exact passage/table verified), **qualified** (conditions/species/method narrower than claimed), **contradicted**, or **unverified** (paywalled/abstract-only).

## Sanity Ranges & Worked Checks

| Verification Field | Pass Criterion | Common Citation Defect |
| --- | --- | --- |
| DOI / PMID resolution | HTTP `200`, title + first author + year match manuscript citation | Hallucinated DOI pointing to an unrelated paper or `404` |
| Retraction / expression of concern | OpenAlex `is_retracted == False` and no retraction notice in CrossRef/PubMed | Citing a retracted paper or uncorrected erratum without disclosure |
| Preprint vs peer-reviewed | Check `type` (`posted-content` = preprint vs `journal-article`) | Citing an outdated bioRxiv/arXiv version when a revised peer-reviewed version exists |
| Claim entailment | Exact section/figure/table confirms quantitative value, sign, and model organism | Secondary "citation drift" (citing a review that misquoted the primary study) |
| Rate limits (free APIs) | PubMed `<= 3 req/s` (no key), OpenAlex/CrossRef polite pool `<= 10 req/s` | Unthrottled bursts trigger HTTP `429` blocks |

## Stop / Reject Conditions

- **Reject** including any DOI, PMID, or quantitative literature figure recalled purely from LLM memory without live registry resolution or user-supplied text verification.
- **Reject** marking a claim "verified" from a title or abstract alone when the claim cites a specific methodological parameter, equation, or negative result inside the full text.
- **Stop** if a cited work returns `is_retracted: true`—flag immediately and do not use it as supporting evidence.

## Acceptance Output

Return per-citation verification table `(claim_id, doi_or_pmid, resolved_title, first_author, year, peer_reviewed_or_preprint, is_retracted, entailment_verdict, inspected_locator)` and list any paywalled/unverified items explicitly.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/literature-and-citation-verification.md)
