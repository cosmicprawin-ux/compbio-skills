<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located decisions

## SD-09 — plm-transfer

**Trigger:** Choosing frozen features versus partial or full PLM adaptation

**Action:** Choose adaptation using a frozen task-specific validation comparison with explicit sequence diversity, mutation-distance regime, label access, parameter fraction and resource budget.

**Assumptions:** Duplicates/conflicting sequence labels and split relatedness are audited before comparison.

**Diagnostic:** Compare a simple head/frozen-feature baseline with candidate adaptation under matched label/split access.

**Failure:** A published large-model or layer-fraction preference is promoted to a universal best setting.

**Limits:** PLMFit fractions and model winners describe its datasets and versions; resource-efficient feature extraction remains a candidate, not a guaranteed optimum.

**Evidence class:** source-supported scientific decision; artifact routing is a local implementation adaptation

Source: PLMFit: benchmarking transfer learning with protein language models for protein engineering; DOI 10.1093/bib/bbaf381. Version: journal fulltext HTML.

## SD-10 — plm-biophysics

**Trigger:** Comparing evolutionary and simulation-pretrained representations

**Action:** Record the pretraining signal and simulation distribution separately from experimental target labels; evaluate complementary representations at matched label budget and extrapolation regime.

**Assumptions:** Simulation-trained and evolutionary baselines have declared training exposure and comparable downstream evaluation.

**Diagnostic:** Separate simulated pretraining knowledge from experimentally validated functional generalization.

**Failure:** Rosetta pretraining is described as measured biological truth or universal transfer.

**Limits:** METL-Global results concern its architectures, pretraining structures and assays; suggested integration of evolutionary and biophysical signals is future work, not an established outcome here.

**Evidence class:** source-supported scientific decision; artifact routing is a local implementation adaptation

Source: Biophysics-based protein language models for protein engineering; DOI 10.1038/s41592-025-02776-2. Version: journal article XML.

## Preserved baseline

[Related skill](../skills/protein-language-models/foundations/protein-model-selection/SKILL.md). Use the linked procedure for its stated scope.
