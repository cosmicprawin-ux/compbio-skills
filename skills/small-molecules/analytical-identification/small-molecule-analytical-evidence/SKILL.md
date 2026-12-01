---
name: small-molecule-analytical-evidence
description: "Adjudicate computational small-molecule MS/MS and NMR identity evidence, separating formula, connectivity, stereochemistry and sample-quality claims."
---

# Adjudicate small-molecule analytical evidence

Use for interpreting supplied spectra, library results, predicted spectra or NMR candidate rankings. This is a scientific evidence review, not an acquisition SOP or a clinical identification service. For file normalization use `small-molecule-spectral-intake`; for database identifier reconciliation reuse `compound-identity-crosswalk`.

Define the requested claim and measured material first: feature annotation, formula, connectivity, relative stereochemistry, absolute stereochemistry, or batch purity. Keep sample/batch, chromatographic feature, scan and candidate molecule distinct. A database structure is a candidate identity; it is not verification of the tested material. Preserve salts, isotopes, protonation, tautomers and stereo uncertainty rather than silently collapsing them to a parent.

Read [the evidence decision guide](../../../../references/guide-dc617c7b06b3bb51.md) for MS/MS versus NMR decision limits and the source-context map. [public source metadata](../../../../citations/by-skill/small-molecule-analytical-evidence.md) records exact snapshots, reuse, rights and qualification.

For MS evidence, retain observed precursor m/z, charge, polarity, proposed adduct, mass calibration/tolerance, isotope envelope, MS level, isolation window, collision-energy value/unit, instrument and processing history when available. Compare ion masses using explicit charge/adduct hypotheses and document mass error; precursor m/z is not neutral molecular mass. An absent adduct blocks an unqualified neutral formula, not the spectrum inventory. Distinguish measured isotope support from inferred formula constraints. A formula consistent with accurate mass and fragments can still represent several constitutional isomers.

Separate measured reference-library matching, predicted-spectrum matching, fingerprint/class prediction, structure retrieval and de novo generation. Retain library accession/version, reference provenance, ionization/adduct and instrument/energy compatibility, preprocessing and score definition. A top score ranks the searched candidates; it is not a probability of identity unless calibration supports that interpretation. A high simulated-spectrum cosine is prediction agreement, not an independent reference measurement. Record candidates excluded before scoring, including whether the true structure could be absent. Do not adopt a universal cosine, ppm or rank cutoff without task-specific validation.

Treat co-isolation, mixed components, in-source fragments and unresolved isotope/adduct assignment as competing explanations. The inspected SIRIUS documentation assumes one fragmented ion species and excludes chimeric spectra; do not apply its single-species result as if it deconvolved a mixture. Preserve contradictory peaks and uncertain background subtraction. A match does not establish purity, concentration or absence of contaminants.

Return a candidate/evidence ledger with observed versus predicted evidence, claim level actually supported, contradictions, unresolved alternatives, source locators and the most discriminating additional evidence needed. Use descriptive labels (formula-supported, connectivity-candidate, relative-stereo-supported, unresolved); these are local reporting labels, not an asserted formal identification standard. Mark absolute stereo and purity separately even if connectivity is supported. Stronger orthogonal evidence can raise a claim only for the material and conditions actually linked. Do not count the same spectrum, a derivative prediction and multiple aggregators as independent confirmation. When asked only to rank candidates, deliver that ranking with its limits rather than fabricating an exact identification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/small-molecule-analytical-evidence.md)
