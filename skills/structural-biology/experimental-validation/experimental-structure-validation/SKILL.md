---
name: experimental-structure-validation
description: "Pair a wwPDB experimental validation report with its deposited coordinate file and verify entry- and residue-level metrics."
---

# Audit experimental structure validation reports

1. Match the report and coordinates by accession, revision, and experimental method. Record how much of the requested model and chain is represented before interpreting metrics.
2. Read geometry metrics and experimental-data fit separately. Preserve the author chain, residue number, insertion code, and model when joining local rows to coordinates. Distinguish absent data metrics from actual zeros.
3. Report outliers with the available denominator and identify exactly which parts of the structure were covered. For alternate conformers use a declared per-residue reduction rule and verify the matching report scope.

## Paper-grounded decision extension

- **SC-V1**: Keep model-only geometry, experimental-data fit and local coverage as separate evidence. Inspect the residues/atoms supporting the requested claim even when global metrics look favorable. Geometry plausibility and percentile rank do not certify correct density fit, ligand presence or function.
- **SC-V2**: Record hydrogen-placement/protonation procedure and distinguish the deposited model from an H-added or flipped derivative. Inspect suggested changes with contact/H-bond evidence and experimental density where available. The 2010 tool descriptions do not establish current defaults or authorize automatic repair; model corrections need current tool behavior and data support.

Source-located scientific decisions and exact version limits are retained in the provenance reference.

## Applicable decision details

For a requested local data-fit audit, bind map/reflection/report revision, physical grid, mask and experimental method to the same coordinates, and retain data/model-bias limitations. Missing R-free, RSRZ or raw data remain missing with reasons; do not replace them with zero or a model-only proxy. An available report or geometry review can still be delivered with unavailable data-fit fields labeled explicitly.

Preserve H-added/flipped/repaired derivatives separately from the deposition and compare contact metrics only under declared hydrogen/protonation conventions.

Paired1CRN/1UBQ wwPDB XML readback with46/76 mapped residues and nullable experimental metrics; local model/data fit and H-added derivatives remain separate evidence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/experimental-structure-validation.md)
