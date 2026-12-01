---
name: crystallographic-rfree-audit
description: "Audit deposited X-ray reflection files for R-free flag availability, work/free partition provenance, and symmetry-related leakage."
---

# Audit crystallographic work and free sets

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Match the observed reflection file to the entry, crystal or wavelength, cell, space-group setting, and reported refinement details. Retain original amplitudes or intensities and uncertainties. Record which field defines the work/free membership and resolve any numeric flag encoding from the file provenance.
2. Tabulate every deposited status, usable observations, and unique reflection counts. Keep the observed and free rows separate from missing, excluded, or unknown labels. Compare available metadata and explain differences in dataset, filtering, or revision.
3. For merged nonanomalous data, canonicalize Miller indices over symmetry and Friedel equivalence. Check for conflicts within each relevant dataset or across files that share a partition. Account for anomalous observations explicitly if present. When transferring flags, verify the reindexing and preserve the original test set.
The [CCP4 FREERFLAG manual](https://www.ccp4.ac.uk/html/freerflag.html) documents different free-set conventions, including CCP4 test value0 and XPLOR test value1. Resolve the convention from actual provenance rather than a column name. Its symmetry-aware generation groups point-group and applicable twin/pseudosymmetry equivalents; changing space-group setting or dataset therefore needs a correspondence audit. The same manual warns that running FREERFLAG can replace an existing FreeR_flag column unless preservation/completion is selected. Keep this audit read-only and preserve membership when converting or extending data.

4. If a deposited partition is absent or ambiguous, report that status and preserve the observed reflections. A newly generated control partition has independent provenance and cannot recover a historical R-free set.

[wwPDB reflection-status dictionary](https://mmcif-east.wwpdb.org/dictionaries/mmcif_pdbx_v50.dic/Items/_refln.status.html), [Gemmi reflection workflow](https://gemmi.readthedocs.io/en/stable/hkl.html)

## Additional decision checks

- For experimental validation beyond basic readback, read [public source metadata](../../../../citations/by-skill/crystallographic-rfree-audit.md). Bind maps/reflections/validation reports to the same coordinate revision, physical grid and experimental method.

These checks preserve the original native/evidence scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/crystallographic-rfree-audit.md)
