---
name: scientific-dataset-curation-and-provenance
description: "Extract and curate supplementary or assay tables into schema-validated, unit-normalized, deduplicated CSV/Parquet datasets with row-level provenance and missingness logs."
---

# Scientific Dataset Curation and Provenance

Transform raw supplementary Excel/CSV/PDF tables into reproducible, schema-validated, unit-normalized, deduplicated datasets while preserving row-level lineage and explicit conflict logs.

## Decision Procedure & Commands

1. **Archive immutable raw inputs first:** Compute SHA-256 digests of every raw downloaded/supplementary file before parsing. Never hand-edit raw files in place—write a deterministic script that reads raw files and emits curated tables plus a companion manifest JSON.
2. **Parse, normalize units, preserve censored values, and track exact source rows:** Watch for spreadsheet corruption (Excel mangling gene names like `MARCH1`/`SEPT2` into dates, silently truncating leading zeros on accessions, or mixing `µM`/`nM` and `kJ/mol`/`kcal/mol`). Keep inequality qualifiers (`>`, `<`, `>=`) in a dedicated `relation` column rather than coercing `>100 µM` to `100.0`.

```python
import hashlib, pandas as pd, numpy as np

raw_path = "supp_table_s1.csv"
raw_sha = hashlib.sha256(open(raw_path, "rb").read()).hexdigest()
df = pd.read_csv(raw_path, dtype=str)  # read as str first to prevent silent accession/date mangling!
df["source_file"] = raw_path
df["source_row"] = np.arange(2, len(df) + 2)  # 1-based CSV line number including header

# Normalize numeric values and explicit units (e.g., kJ/mol -> kcal/mol; nM/uM -> M):
df["val_num"] = pd.to_numeric(df["value_raw"].str.lstrip("<>="), errors="coerce")
df["relation"] = df["value_raw"].str.extract(r"^([<>=]+)").fillna("=")
df["ddg_kcal"] = np.where(df["unit"].str.lower() == "kj/mol", df["val_num"] / 4.184, df["val_num"])

# Audit duplicates & conflicts explicitly before deduplicating:
key_cols = ["uniprot_id", "mutation", "ph", "temp_k"]
dup_mask = df.duplicated(subset=key_cols, keep=False)
df[dup_mask].to_csv("curation_conflicts.csv", index=False)
df.to_parquet("curated_dataset.parquet", index=False)
```

3. **Separate raw missingness from zero and record exact exclusion accounting:** Emit a curation funnel (`n_raw -> n_parsed -> n_unit_valid -> n_deduped -> n_final`) and write every dropped or conflicting row with its reason code into a separate `rejected_rows.csv` artifact.

## Sanity Ranges & Worked Checks

| Curation Check | Expected Contract | Common Silent Bug |
| --- | --- | --- |
| Read dtype policy | Read IDs/accessions as `str` first (`dtype=str`) | Pandas/Excel turns `00123` into `123` or `SEPT1` into `2026-09-01` |
| Censored measurements (`>100 µM`) | Dedicated `relation` column (`=`, `>`, `<`) + numeric value | Stripping `>` treats inactive bounds as exact measured potency |
| Unit harmonization | Explicit conversion table (`1 kcal/mol = 4.184 kJ/mol`; `1 µM = 1e-6 M`) | Mixing `kJ/mol` and `kcal/mol` introduces a `4.184x` scale error |
| Missingness encoding | Explicit `NaN` / `NA` with reason flag (`not_measured`, `below_lod`) | Imputing missing values with `0.0` corrupts distributions and averages |
| Duplicate conflict policy | Log replicate spread (`SD`) and pre-declared aggregation rule (median/mean/exclude) | Silent `drop_duplicates(keep="first")` hides discordant literature records |

## Stop / Reject Conditions

- **Reject** any curated dataset lacking raw-file SHA-256 digests, explicit unit/sign definitions, or row-level provenance (`source_file`, `source_row`, DOI/accession).
- **Reject** silently dropping censored values (`>100 µM`), converting `NA` to `0`, or averaging discordant replicates without recording the spread and conflict count.
- **Stop** if date-mangled gene symbols (`1-Mar`, `2-Sep`), malformed SMILES, or unmapped wild-type residues appear in the schema validation pass.

## Acceptance Output

Return raw-file SHA-256 manifest, deterministic curation script, schema/unit dictionary, row-accounting funnel (`n_raw -> n_final`), `curation_conflicts.csv` / `rejected_rows.csv` summary, and Parquet/CSV output digest.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/scientific-dataset-curation-and-provenance.md)
