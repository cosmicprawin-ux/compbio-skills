---
name: protein-homology-search
description: "Run and audit a local protein sequence search with pinned query and target provenance, alignment span, coverage direction, and appropriate control sequences."
---

# Local Protein Sequence Homology Search (MMseqs2 / BLAST / HMMER)

Execute and audit local protein sequence searches (`MMseqs2`, `BLASTp`, `HMMER`) with explicit database snapshots, bidirectional vs local coverage semantics, exact `fident` scaling, and leakage-free annotation-transfer rules.

## Decision Procedure & Commands

1. **Pin binary version, target database snapshot, and exact tabular column contract:** Never infer column order or `0–1` vs `0–100%` identity scales from filenames! In `MMseqs2`, `fident` is fractional (`0.0–1.0`, whereas `pident` is `0–100`), endpoints `qstart..qend` / `tstart..tend` are 1-based inclusive, and each sequence's consumed span uses its OWN endpoints (`qend - qstart + 1`) divided by its own length (`qlen`)—gapped `alnlen` is NOT both residue spans.
2. **Run `mmseqs easy-search` with explicit sensitivity, coverage mode, and output schema:**

```bash
# Local MMseqs2 search (explicit --cov-mode: 0=bidirectional, 1=target cov, 2=query cov):
mmseqs easy-search query.fasta target_db hits.tsv tmp_mmseqs \
  -s 7.5 -e 1e-3 -c 0.5 --cov-mode 0 \
  --format-output "query,target,fident,alnlen,qstart,qend,qlen,tstart,tend,tlen,qcov,tcov,evalue,bits"
# Verify actual fractional identity scale (0-1) and filter high-confidence full-domain homologs:
awk -F'\t' '$3 >= 0.30 && $11 >= 0.70 && $12 >= 0.70 && $13 <= 1e-5 {print $1,$2,$3,$11,$12,$13,$14}' hits.tsv | head -n 20
```

3. **Distinguish local domain matches from full-length homology & respect version fixes:** A 100%-identical 100-residue domain fragment is a valid local domain hit even when it fails an `80%` bidirectional full-length filter—always report unaligned regions and domain context before transferring full-protein function. For MMseqs2 paired MSAs, check the [release 20 `result2msa` fix](https://github.com/soedinglab/MMseqs2/releases/tag/20-ae60e) (release 19 wrote `pairaln` dummy rows as 1-residue hits instead of all-gap rows).
4. **Enforce temporal/ontology discipline when benchmarking function transfer:** Freeze training annotation snapshots by **earliest experimental annotation date** (not current import date), separate GO namespaces (`MF`/`BP`/`CC`), and compare against naive-frequency baselines.

## Sanity Ranges & Worked Checks

| Parameter / Metric | Typical Guidance | Failure / Pitfall |
| --- | --- | --- |
| `fident` vs `pident` (`MMseqs2`) | `fident` in `[0.0, 1.0]`; `pident` in `[0.0, 100.0]` | Filtering `fident >= 30` instead of `0.30` silently drops 100% of hits! |
| `--cov-mode` (`MMseqs2`) | `0` = bidirectional (`qcov & tcov >= c`); `2` = query only; `1` = target only | Using `--cov-mode 0` for short domain queries misses full-length multidomain targets |
| Twilight zone (`20–30%` id) | Verify with profile HMM (`HMMER`/`HHblits`) or 3D structure (`Foldseek`) | Raw sequence identity `< 25%` has high false-positive rate without strong E-value/profile support |
| Sensitivity `-s` (`MMseqs2`) | `4.0` (fast clustering), `5.7` (default), `7.5` (high sensitivity, near BLASTp) | Low `-s` misses remote homologs (`< 30%` identity) |
| Low-complexity / coiled coils | Enable composition bias correction (`--comp-bias-corr 1`) | Unmasked composition bias produces spurious `< 1e-10` hits on disordered regions |

## Stop / Reject Conditions

- **Reject** claiming full-protein functional equivalence solely from a short local high-identity fragment or small `E-value` without inspecting `qcov`, `tcov`, and domain architecture.
- **Reject** mixing `fident` (`0–1`) and `pident` (`0–100`) thresholds or assuming tabular column positions without inspecting the exact `--format-output` string.
- **Stop** if using MMseqs2 release 19 paired alignments (`result2msa`) without verifying that unpaired dummy rows are all-gap rows (upgrade to release 20+ or audit rows explicitly).

## Acceptance Output

Return tool version (`MMseqs2`/`BLASTp`/`HMMER`), target database release/size, exact `--format-output` and `--cov-mode` flags, identity scale (`0–1` vs `0–100`), filtered hit table `(query, target, fident, qcov, tcov, evalue, bits)`, and functional-transfer limits. See [paper decisions and limits](../../../../references/guide-b96446ac0dbfc17e.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-homology-search.md)
