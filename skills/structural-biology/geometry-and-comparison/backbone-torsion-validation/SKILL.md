---
name: backbone-torsion-validation
description: "Compute and verify protein backbone phi and psi torsions against a matched structure report, with chain-break, angle-wrapping and missing-backbone checks."
---

# Verify backbone torsions and reference classifications

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Match the deposition and model to the validation report. Join residues by author chain, number, insertion code and residue identity. Select a consistent backbone conformer before using alternate locations.
2. Require the complete atom quartet for each torsion and connected peptide neighbors. For residue i, use C(i−1), N(i), CA(i), C(i) for phi and N(i), CA(i), C(i), N(i+1) for psi. Report terminal or geometrically disconnected residues separately.
3. Compare angles with the circular difference in degrees. Retain the coordinate source, angle convention and reference precision. Include a chain-break and wraparound control.
4. Trace favored, allowed and outlier categories to the reference classifier and its residue class. If computing classifications independently, record the matching library and version, including its treatment of glycine, proline, pre-proline and Ile/Val. A successful angle match establishes geometric agreement.

[wwPDB X-ray validation guide](https://west.k8s.wwpdb.org/validation/2016/XrayValidationReportHelp), [MolProbity reference distributions](https://pmc.ncbi.nlm.nih.gov/articles/PMC5734394/)

## Execution and evidence

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/backbone-torsion-validation.md)
