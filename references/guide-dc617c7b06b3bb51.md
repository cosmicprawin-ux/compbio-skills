<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Evidence decisions and inspected context

## MS/MS evidence is conditional

MassSpecGym arXiv:2410.23326v3 (14 February 2025), PDF pages 5–6, Section 3.2: the spectrum may be an incomplete view of a molecule; top-k alternatives are appropriate. Formula-given tasks are a separate, easier setting. Retrieval ranks a defined candidate set, while spectrum simulation predicts spectra from a graph plus measurement metadata. Local implication: record the task, candidate coverage, formula privilege and instrument/adduct/energy context before comparing scores. A benchmark hit rate is not a posterior identity probability for an unknown batch. Page 8, Section 3.4: split by molecular similarity rather than assigning replicate spectra at random; local implication: preserve molecule and scan grouping if the handoff is later evaluated. No benchmark was executed here.

SIRIUS methods snapshot, headings `Molecular formula identification with SIRIUS` and `Improved molecular formula identification with ZODIAC`: distinguish isotope-pattern and fragmentation-tree formula support from downstream fingerprint/database structure annotation. The text immediately before the ZODIAC heading states the single-fragmented-ion assumption and lack of chimeric-spectrum support. Local implication: a mixture alert limits the single-species inference; do not just increase confidence from a top score. The page's lipid-specific discussion also limits exact stereo assignments; do not generalize lipid class annotations to full stereochemical identity.

## NMR structure rankings

DP4-AI (Howarth, Ermanis and Goodman, Chemical Science 2020, DOI 10.1039/D0SC00442A), archived JATS XML: `Introduction` explains that DP4 probabilities assume one supplied/generated structure is correct, and distinguishes relative stereo and other candidate variants. `Computational methods` records the study's conformer/DFT/solvent choices; these are historical study settings, not a validated universal prescription. `Program description` describes phasing, baseline correction, peak selection, solvent removal, integrals and possible incomplete-relaxation deviations. `Assignment algorithm` explains scaling, overlapping/degenerate carbon signals and assignment penalties. Local implication: preserve raw versus processed evidence and candidate/assignment/conformer uncertainty; do not treat automated shift assignment as an absolute-configuration or purity certificate. The reported authors' study results do not measure this skill's performance. Supplementary information and raw spectra were not downloaded or reviewed.

## Local scientific safeguards

Separate chemical formula, connectivity, relative stereo, absolute stereo and batch purity claims. Accurate mass cannot distinguish isomers sharing a formula. Achiral enantiomer ambiguity and the inability to infer quantitative purity from generic match scores/relative peak areas are scientific interpretation safeguards in this local synthesis; they are not newly validated numerical findings. Use any supplied orthogonal standard, chromatographic or stereochemical evidence only with its actual conditions and sample linkage. this procedure does not provide laboratory procedures or thresholds.

## Reuse boundaries

`compound-identity-crosswalk` selected canonical instructions were inspected for stereo/isotope/charge/salt ambiguity and exact versus connectivity relations. `compound-priority-table-intake` selected instructions were inspected for source hashes, long observations, join cardinality, missingness and measured/predicted flags. Their documented context does not transfer to new MS/MS/NMR work.
