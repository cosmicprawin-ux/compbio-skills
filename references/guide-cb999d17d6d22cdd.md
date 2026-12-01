<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located decisions

Paraphrased adaptations for the named skill. Only the listed source passages were inspected; no universal thresholds or reproduced engine performance are claimed.

## sc-p2

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Comparing predictors or reporting candidate success after sampling

**Action:** Separate the model-ranked candidate from an oracle selected using experimental reference RMSD. Match target task, sample budget, alignment/mask and evaluation definition before comparing scores.

**Assumptions:** The reference, native label-chain mapping and candidate inventory are fixed independently of model selection.

**Diagnostic:** Record ranked-result and best-of-samples reference metrics separately, with failed/unassessable cases and exact evaluated region.

**Failure:** Reference RMSD chooses the delivered candidate while its result is labeled deployable ranking performance.

**Interpretation limit:** FoldBench rankings and LRMSD/LDDT-PLI thresholds describe its dated versions/tasks; they are not universal ligand correctness or affinity rules.

## sc-d1

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Reviewing a low-RMSD or PB-valid docking pose

**Action:** Report chemical consistency, intramolecular plausibility, receptor/cofactor clashes and reference-pose recovery separately. Preserve an exact-state audit in addition to PoseBusters-normalized chemical checks.

**Assumptions:** Reference state, receptor frame/cofactors and validation configuration/version are known.

**Diagnostic:** Check exact isotope/charge/protonation/stereo ledger as well as normalized PB checks and symmetry-aware receptor-aligned RMSD.

**Failure:** PB-valid or low RMSD is used to certify exact microstate preservation or measured binding affinity.

**Interpretation limit:** The paper normalizes charge/protonation and removes isotopes for one chemical comparison; its pass is not an exact-state or experimental-binding certificate.

## sc-d2

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Selecting geometry/energy/clash thresholds or minimizing docked structures

**Action:** Name the validation configuration and thresholds; preserve raw and minimized poses and evaluate both under the same reference/frame. Use failed checks diagnostically instead of hiding them with relaxation.

**Assumptions:** A force-field model applies to the chemical state and failure/non-parameterization is retained.

**Diagnostic:** Report the individual pass/fail/not-computed flags and before/after reference metrics.

**Failure:** One tolerance or energy ratio is promoted into a universal physical law; minimization overwrites the evaluated raw output.

**Interpretation limit:** Paper tolerances were chosen on particular crystal benchmark sets; UFF plausibility is not a binding free-energy calculation.

## sc-d3

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Interpreting docking results for pose generation, screening enrichment or potency ordering

**Action:** Choose which of these distinct tasks is being assessed and require matched controls/reference labels for that task. Do not infer affinity ranking from pose recovery or screening enrichment.

**Assumptions:** Target state, chemistry/preparation and assay context are matched; historical package versions are acknowledged.

**Diagnostic:** For pose tasks compare generation and ranking; for screening preserve active/decoy definitions; for potency compare measured compatible endpoint values with appropriate uncertainty.

**Failure:** A good recovered pose or enriched active set becomes a quantitative affinity claim.

**Interpretation limit:** The inspected CASP16 methods provide separate pose and affinity tasks, stage-specific information and evaluation definitions. Neither that dated benchmark nor an older citation establishes a current engine ranking, universal rejection of docking or mandatory preparation settings.


## Checked primary and historical bibliography scope

The current task/label separation is supported by the actually inspected [CASP16 primary methods](https://doi.org/10.1002/prot.70061), sections2.1–2.4, and PoseBusters chemical/geometry/reference-pose methods. Warren et al.2006 DOI10.1021/jm050362n was subsequently inspected in the university-hosted20-page PDF: Evaluation Methodology (printed5913–5916) and Discussion/MethodsA–B (printed5927). It separately defines pose recovery, screening/lead identification and same-target affinity correlation; pose success did not imply affinity-ranking success in its dated eight-target study. Its historical software, mixture of endpoint types across targets and expert preparation are not current universal settings. No current engine ranking or universal failure conclusion follows. The local receipt preserves the expired-certificate transport qualification; title, authors, DOI and method body were checked.
