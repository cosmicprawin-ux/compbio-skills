---
name: biophysics-database-api-lookup
description: "Query and reconcile live public biomedical databases (RCSB PDB, UniProt, PubChem, ChEMBL, ClinVar, gnomAD, Ensembl, STRING, Reactome) with rate limits, release pinning and identifier crosswalks."
---

# Public Biophysics and Biomedical Database API Lookup

Retrieve and reconcile structured records across free, zero-key public scientific REST APIs (`RCSB PDB`, `UniProt`, `PubChem`, `ChEMBL`, `ClinVar`, `gnomAD`, `Ensembl`, `STRING`, `Reactome`) with strict identifier crosswalks, release timestamps, and rate-limit discipline.

## Decision Procedure & Commands

1. **Pin canonical primary identifiers before cross-referencing:** Never join databases on gene symbols or common drug names alone—use primary stable accessions (`UniProtKB` accession + isoform, `PDB`/`mmCIF` entry + `auth_asym_id`, `InChIKey`/`ChEMBL ID`/`PubChem CID`, `HGVS`/`rsID` + `GRCh38` coordinates, `Ensembl ENSG/ENST/ENSP`).
2. **Use bounded, rate-limited free REST endpoints with explicit retrieval timestamps:**

```python
import urllib.request, json, time

def fetch_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "compbio-lookup/1.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())

# Zero-key free public REST endpoints (respect per-host rate limits!):
pdb_entry = fetch_json("https://data.rcsb.org/rest/v1/core/entry/1UBQ")
uniprot   = fetch_json("https://rest.uniprot.org/uniprotkb/P0CG48.json")
chembl    = fetch_json("https://www.ebi.ac.uk/chembl/api/data/molecule/CHEMBL25.json")
pubchem   = fetch_json("https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/aspirin/property/CanonicalSMILES,InChIKey,MolecularWeight/JSON")
print("PDB title:", pdb_entry["struct"]["title"], "| UniProt len:", uniprot["sequence"]["length"], "| ChEMBL pref:", chembl["pref_name"])
```

3. **Reconcile residue numbering and chemical state across databases:** Always bridge UniProt canonical coordinates to PDB `auth_seq_id` via **SIFTS** (`https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{pdb_id}`)—PDB residue numbering frequently carries N-terminal expression tags, offsets, or insertion codes. For small molecules, verify `InChIKey` first-block (connectivity) vs full 27-char `InChIKey` (stereochemistry + protonation) across PubChem and ChEMBL.

## Sanity Ranges & Worked Checks

| Public Resource | Free REST Base URL | Rate Limit & Critical Crosswalk Pitfall |
| --- | --- | --- |
| **RCSB PDB** | `https://data.rcsb.org/rest/v1/core/entry/{id}` | Check `experimental_method`, resolution, and `SIFTS` UniProt numbering offset |
| **UniProtKB** | `https://rest.uniprot.org/uniprotkb/{acc}.json` | Distinguish canonical vs isoform (`-2`) and propeptide/signal-peptide cleavage |
| **PubChem** | `https://pubchem.ncbi.nlm.nih.gov/rest/pug/...` | `<= 5 req/s`; verify `IsomericSMILES` and salt-stripped parent CID |
| **ChEMBL** | `https://www.ebi.ac.uk/chembl/api/data/...` | Never mix `IC50`, `Ki`, `Kd`, `EC50` or different `assay_type` (`B` vs `F`) |
| **ClinVar / Ensembl / gnomAD** | `eutils.ncbi.nlm.nih.gov` / `rest.ensembl.org` / GraphQL | Pin `GRCh38` vs `GRCh37`, review stars (`ClinVar`), and `MANE Select` transcript |
| **STRING / Reactome** | `string-db.org/api/json/...` / `reactome.org/ContentService/...` | Separate physical binding (`physical` network) from text-mining/coexpression edges |

## Stop / Reject Conditions

- **Reject** merging UniProt mutation indices directly onto PDB residue numbers without a verified SIFTS/sequence alignment map.
- **Reject** querying external APIs when network access is disabled by local policy or without recording exact retrieval date, API endpoint, and database release version.
- **Stop** before treating STRING combined score or unreviewed `0-star` ClinVar submissions as validated direct physical or clinical evidence.

## Acceptance Output

Return query receipt `(source, canonical_id, endpoint_url, retrieval_utc_date, release_version)`, verified identifier crosswalk (`UniProt <-> PDB/SIFTS`, `InChIKey <-> ChEMBL/PubChem`, `GRCh38 <-> MANE`), extracted fields with units, and failed/rate-limited queries.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/biophysics-database-api-lookup.md)
