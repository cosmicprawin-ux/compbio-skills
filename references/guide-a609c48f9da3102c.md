<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located decisions

## SD-03 — docking-casp16

**Trigger:** Comparing pose and affinity predictions in a blind challenge

**Action:** Report pose recovery and affinity ranking separately; declare reference alignment/symmetry, affinity metric, experimental-error assumptions and previously disclosed target exclusions.

**Assumptions:** Reference identities, label provenance and stage-specific information availability are fixed.

**Diagnostic:** Keep pose metrics, Kendall ranking and any uncertainty sensitivity analysis in distinct columns.

**Failure:** Low ligand RMSD is used as proof of accurate affinity or label disclosure is ignored.

**Limits:** CASP16 experimental-error values are assessment assumptions, not universal IC50 error bars or deployment guarantees.

**Evidence class:** source-supported scientific decision; artifact routing is a local implementation adaptation

Source: Assessment of Pharmaceutical Protein–Ligand Pose and Affinity Predictions in CASP16; DOI 10.1002/prot.70061. Version: journal article XML.

## SD-04 — cofold-physics

**Trigger:** Interpreting cofold confidence or recovered poses as physical specificity

**Action:** Use chemically motivated receptor/ligand perturbation challenges to test sensitivity; retain the unmodified prediction and inspect contacts and clashes in addition to pose similarity.

**Assumptions:** Perturbation definitions and model/checkpoint settings are documented.

**Diagnostic:** A retained ATP pose after removal of interacting side chains is reported as stress-test insensitivity.

**Failure:** A plausible retained pose is called evidence of preserved binding.

**Limits:** Adversarial mutations are computational challenges; without independent binding measurements they do not certify nonbinders or prove the models learn no physics.

**Evidence class:** source-supported scientific decision; artifact routing is a local implementation adaptation

Source: Investigating whether deep learning models for co-folding learn the physics of protein-ligand interactions; DOI 10.1038/s41467-025-63947-5. Version: journal article XML.

## SD-05 — affinity-input-shift

**Trigger:** Deploying crystal-trained affinity predictors on generated complexes

**Action:** Evaluate the actual input-generation regime (crystal, apo-docked, predicted-receptor docked or cofolded); compare pose selection and averaging only on matched held-out labels.

**Assumptions:** Dataset/task and structure source are known; evaluation labels remain protected.

**Diagnostic:** Report performance by structure source and retain the baseline single-pose result.

**Failure:** Indiscriminate multipose averaging is assumed to restore crystal-input performance.

**Limits:** The reported evidence is CASF-2016 and specific model/structure generators; it does not establish prospective nonbinder discrimination or a universal averaging rule.

**Evidence class:** source-supported scientific decision; artifact routing is a local implementation adaptation

Source: Robustness of Protein–Ligand Binding Affinity Prediction Models to Docked and Predicted Structures; DOI 10.1021/acs.jcim.6c00592. Version: journal article XML.

## Preserved baseline

[Related skill](../skills/docking-and-screening/intake/docking-evidence-review/SKILL.md). Use the linked procedure for its stated scope.
