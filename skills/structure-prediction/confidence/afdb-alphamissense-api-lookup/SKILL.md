---
name: afdb-alphamissense-api-lookup
description: "Query AlphaFold Database (AFDB) CC-BY-4.0 REST API for predicted structures, pLDDT/PAE confidence and AlphaMissense pathogenicity scores with explicit licensing and ΔΔG boundaries."
---

# AlphaFold Database and AlphaMissense API Lookup

Retrieve AlphaFold Database (AFDB) predicted structures, PAE/pLDDT metadata, and EBI-integrated AlphaMissense human pathogenicity scores cleanly while respecting confidence bounds, license terms, and structural vs stability boundaries.

## Decision Procedure & Commands

1. **Resolve exact UniProt accession & isoform before querying:** AFDB indexes canonical UniProt accessions (`https://alphafold.ebi.ac.uk/api/prediction/{uniprot}`, free unauthenticated REST API under **CC-BY-4.0**). Verify that the returned `uniprotSequence` matches your experimental construct length and isoform—AFDB models monomers without cofactors, ligands, PTMs, or oligomer partners.
2. **Fetch AFDB metadata, PAE URL, and AlphaMissense score links cleanly:**

```python
import urllib.request, json

uniprot = "P04637"  # human TP53 canonical UniProt accession
url = f"https://alphafold.ebi.ac.uk/api/prediction/{uniprot}"
with urllib.request.urlopen(url, timeout=15) as r:
    entries = json.loads(r.read().decode())

e = entries[0]  # long proteins (>2700 aa) split into overlapping fragments F1, F2...
print({
    "entryId": e["entryId"], "latestVersion": e["latestVersion"],
    "seq_len": len(e["uniprotSequence"]), "global_pLDDT": e.get("globalMetricValue"),
    "cifUrl": e["cifUrl"], "paeDocUrl": e["paeDocUrl"],
    "amAnnotationsUrl": e.get("amAnnotationsUrl"),  # EBI-integrated AlphaMissense CSV/Hg38 annotations
})
```

3. **Use AlphaMissense appropriately alongside biophysical `ΔΔG`:** AlphaMissense predicts **clinical missense pathogenicity** (`0.0–1.0`, calibrated against evolutionary + structural context)—it does NOT directly output folding `ΔΔG` (`kcal/mol`) or binding affinity, and cannot distinguish loss-of-function stability collapse from gain-of-function active-site disruption without complementary structure/`ΔΔG` analysis.
4. **Respect dataset licensing boundaries:** AFDB REST structures and EBI-integrated entries are **CC-BY-4.0** (cite Varadi et al. / Jumper et al. / Cheng et al.). Bulk AlphaMissense downloads from Zenodo/GCS can carry **CC-BY-NC-SA 4.0** on selected bundles—always verify the exact record license before redistribution.

## Sanity Ranges & Worked Checks

| Metric / Field | Interpretation Band | Caution / Pitfall |
| --- | --- | --- |
| `pLDDT` (`0–100`) | `> 90` very high; `70–90` confident backbone; `50–70` low; `< 50` likely disordered | Low-pLDDT tails/loops are not rigid atomic coordinates for docking or MD |
| `PAE` (`Å`) | `< 5 Å` confident relative domain packing; `> 15 Å` uncertain orientation | High per-domain pLDDT does NOT imply accurate inter-domain packing |
| AlphaMissense score (`0–1`) | `< 0.34` likely benign; `0.34–0.564` ambiguous; `> 0.564` likely pathogenic | Pathogenicity != thermodynamic `ΔΔG` (`kcal/mol`) and is human-proteome specific |
| Long proteins (`> 2700 aa`) | Returned as overlapping `F1, F2, ...` fragments | Never silently take `entries[0]` without checking full sequence coverage |
| Missing context | Monomer apo sequence only | Omits bound ligands, metals, glycans, PTMs, and multimeric interfaces |

## Stop / Reject Conditions

- **Reject** mapping mutation positions onto an AFDB structure without verifying `uniprotSequence[pos - 1] == wt_aa` and exact isoform identity.
- **Reject** equating an AlphaMissense score (`> 0.564`) with quantitative destabilization (`ΔΔG > 2 kcal/mol`) or using AlphaMissense for clinical diagnosis.
- **Stop** if the target requires a ligand-bound holo pocket or multimer interface—predict the full complex (AF3/Boltz-2) or use an experimental PDB structure instead.

## Acceptance Output

Return UniProt accession, AFDB `entryId` and version, sequence-match check, global + local-site `pLDDT`/`PAE`, AlphaMissense score & class (with exact source/license citation), and explicit monomer/non-clinical caveats.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/afdb-alphamissense-api-lookup.md)
