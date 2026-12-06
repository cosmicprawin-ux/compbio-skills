---
name: protein-charge-extinction-review
description: "Calculate and verify sequence-based protein charge curves, theoretical isoelectric points and 280-nm extinction coefficients with explicit terminal and disulfide assumptions."
---

# Review protein charge and extinction estimates

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Pin the exact sequence, construct and terminal chemistry. Identify modifications, noncanonical residues, tags and disulfide state that may affect charge, mass or absorbance. Record whether the sequence represents a precursor or mature experimental construct.
2. State the pKa model and terminal rules when computing charge as a function of pH. Biopython1.84's IsoelectricPoint model counts one free N- and C-terminus and every cysteine as a titratable thiol; selecting an oxidized extinction estimate does not change that charge model. For capped termini or known cystines, use a justified modified charge model or state the mismatch explicitly.
   Check charge monotonicity and locate a zero with a documented root finder. [Versioned charge-model source](https://github.com/biopython/biopython/blob/biopython-184/Bio/SeqUtils/IsoelectricPoint.py). Preserve any failure to bracket the zero and distinguish theoretical pI from a measured value.
3. For the standard sequence estimate at 280 nm, calculate molar extinction from Trp and Tyr counts and the assumed number of cystine pairs. Record units and distinguish molarity-based extinction from absorbance or mass concentration. For the standard aqueous 280-nm estimate use 5500 per Trp, 1490 per Tyr and 125 per cystine pair in M^-1 cm^-1; additional absorbing chromophores are outside that composition-only formula.
   Absorbance additionally needs molar concentration and path length through A = epsilon c l; epsilon divided by molecular weight is a mass-specific coefficient, not absorbance by itself. [ProtParam handbook excerpt](https://web.expasy.org/protparam/protparam-doc.html). A maximum-pairing estimate needs independent disulfide evidence before use as a structural assertion.
4. Verify residue counts, input symbols and an independent evaluation of the numerical formula. Report the sequence and pKa model alongside the charge, pI and extinction estimate.

## Practical result and retained limits

The historical free-terminus Biopython 1.84 controls gave theoretical pI 6.562/5.725 for ubiquitin/crambin, reduced extinction 1490/2980 M^-1 cm^-1 and all-cysteine-pair crambin estimate 3355 M^-1 cm^-1. Keep those as sequence/model-specific examples, not expected values for other constructs. Return the charge curve, root/bracketing status, pKa/terminal policy, aromatic/cystine counts and molar extinction units.

If a root is not bracketed, retain the failure and still report valid charge/extinction calculations.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-charge-extinction-review.md)
