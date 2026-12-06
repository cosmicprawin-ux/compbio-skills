# Changelog

## 0.4.0

- Expand the catalog to **372 stable scientific skills** across 16 subject branches, adding cross-cutting scientific rigor guides (`experimental-and-statistical-rigor-audit`, `scientific-dataset-curation-and-provenance`, `literature-and-citation-verification`, `numerical-reproducibility-and-failure-triage`), core biophysics/structural guides (OpenMM lifecycle, protein mutation ΔΔG curation, PROPKA/DelPhi/APBS pKa review, MolProbity/USalign/DSSP/FreeSASA quality audits, PLUMED collective-variable audits, Foldseek structural homology), and open-model/public-API bridges (AFDB/AlphaMissense, AlphaGenome, TxGemma, CellGemma, local MMseqs2/ColabFold MSA, GNINA ML vs. physics rescoring, and public bio-database REST crosswalks).
- Standardize **65 core playbooks** with runnable CLI/Python/R snippets, compact Markdown sanity-range tables with explicit units, and Stop/Reject failure diagnostics.
- Expand `WORKFLOWS.md` and `navigation/workflows.json` to **35 end-to-end workflows** (`93.5%` skill coverage across all 16 branches) with bidirectional `workflow_ids`, curated catalog `keywords`, cleaned `search_aliases`, and automated hygiene checks in `scripts/validate_library.py`.

## Initial Public Release

- Establish the source-linked scientific skill library under `skills/` organized by subject branch, with schema-1 SHA-256-pinned `catalog.json`, primary-source `citations/` and `citations/BIBLIOGRAPHY.md`, shared decision `references/`, and clean separation from operational execution and site-specific skills in CompBio Agent.
