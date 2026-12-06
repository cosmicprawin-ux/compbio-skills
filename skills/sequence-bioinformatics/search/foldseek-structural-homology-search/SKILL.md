---
name: foldseek-structural-homology-search
description: "Run and audit Foldseek 3Di structural homology searches against PDB or AFDB with explicit alignment mode, TM-score, E-value, coverage and predicted-structure confidence caveats."
---

# Foldseek Structural Homology Search

Execute and interpret `foldseek easy-search` structural database queries using the 3Di + AA structural alphabet with explicit alignment modes, bidirectional coverage checks, and AFDB confidence filters.

## Decision Procedure & Commands

1. **Record query provenance, target database snapshot, and alignment mode:** Pin exact Foldseek binary version, database release (`PDB`, `AFDB50`, `AFDB-SwissProt`, `ESMAtlas`), and `--alignment-type`: `1` (TM-align, slower, reports exact `alntmscore`), `2` (3Di+AA Gotoh-Smith-Waterman, default fast mode).
2. **Run `foldseek easy-search` with explicit output columns (including TM-score, LDDT, coverage, and E-value):**

```bash
foldseek easy-search query.cif /path/to/target_db hits.tsv tmp_fs \
  --alignment-type 2 \
  -c 0.5 --cov-mode 0 \
  --format-output "query,target,fident,alnlen,evalue,bits,qcov,tcov,alntmscore,qtmscore,ttmscore,lddt,prob"
# Inspect high-confidence structural homologs (e.g., prob >= 0.9 or TM-score >= 0.5 with mutual coverage):
awk -F'\t' '$9 >= 0.5 && $7 >= 0.5 && $8 >= 0.5 {print $1,$2,$3,$5,$7,$8,$9,$12,$13}' hits.tsv | head -n 20
```

3. **Distinguish local domain matches from full-length fold homology:** Inspect `qcov`, `tcov`, `qtmscore`, `ttmscore`, and `lddt` together. A high `qtmscore` with low `tcov` indicates your query matches a single domain inside a large multidomain target (use `--cov-mode 2` for query coverage or `--cov-mode 0` for bidirectional coverage).
4. **Apply predicted-structure caveats for AFDB/ESMAtlas hits:** Foldseek treats coordinates geometrically; low-pLDDT disordered loops or artificial alpha-helical ribbons in AFDB models can produce spurious high-bitscore local hits. Check query/target pLDDT (`>70`) and verify top hits with independent structural alignment (`USalign`/`TM-align`).

## Sanity Ranges & Worked Checks

| Metric / Flag | Typical Interpretation Band | Caution / Pitfall |
| --- | --- | --- |
| `alntmscore` / `qtmscore` / `ttmscore` | `>= 0.5` same fold superfamily; `>= 0.7` close structural homolog | Always distinguish query- vs target-normalized TM-score on unequal lengths |
| `prob` (Foldseek homology probability) | `>= 0.90` strong homolog; `0.5–0.9` twilight zone | Calibrated on SCOPe domain families; check coverage + pLDDT |
| `evalue` | `< 1e-3` significant; `< 1e-5` high confidence | Depends on target database size (`AFDB` vs `PDB`) |
| `qcov` / `tcov` | `>= 0.5–0.8` for full-domain homology | Low coverage (`< 0.3`) often reflects short helix/coiled-coil motifs |
| Low-complexity / coiled coils | Mask or inspect `fident` + secondary structure | Long single helices match unrelated coiled coils with misleadingly low E-values |

## Stop / Reject Conditions

- **Reject** claiming remote structural homology from an AFDB/ESMAtlas hit whose aligned region has low model confidence (`pLDDT < 60–70`) or consists solely of a single exposed alpha-helix / coiled-coil segment.
- **Reject** comparing `E-values` directly across databases of different sizes (`PDB` vs `AFDB50`) without noting database cardinality.
- **Stop** before inferring identical enzymatic function solely from `TM-score > 0.5`—verify active-site residue conservation and catalytic geometry separately.

## Acceptance Output

Return Foldseek version, target database release, `--alignment-type` and coverage flags, filtered hit table (`query, target, fident, evalue, qcov, tcov, qtmscore, ttmscore, lddt, prob`), pLDDT/coiled-coil sanity check, and functional-transfer limits.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/foldseek-structural-homology-search.md)
