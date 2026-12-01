---
name: induced-proximity-evidence-review
description: "Review PROTAC and molecular-glue evidence across ternary binding, productive ubiquitination and context-dependent target degradation, including structural-model and dose/time-response limits."
---

# Review induced-proximity evidence

Use for evidence interpretation or comparison of degraders and other induced-proximity compounds. First identify whether the claim concerns binding, proximity, ubiquitination, degradation or a downstream phenotype; induced proximity need not cause degradation. Preserve the user's requested scope. This review authorizes no synthesis, installations, remote jobs or experiments.

Build a compound–target–recruiter–context ledger. Record the full chemical graph, stereochemistry and form; PROTAC warheads, attachment vectors and linker; or a glue's recruited partners without forcing an artificial two-warhead/linker decomposition. Preserve target/recruiter sequence, construct/domain/full-length identity, mutations, expression and cell background. Distinguish purified-protein measurements, live-cell proximity/engagement, endogenous target abundance and tagged reporters.

Keep an evidence ladder: a modeled or observed ternary assembly supports a structural/proximity claim; productive ubiquitin transfer needs its own evidence; target loss needs abundance measurements; a phenotype needs a separate causal argument. A favorable modeled energy, BSA, stable MD trajectory or PLM score is not measured cooperativity, ubiquitination, DC50 or Dmax. Even a ternary crystal structure can omit full ligase architecture, accessible substrate lysines or cellular exposure. Read [mechanistic decisions](../../../../references/guide-6a4db3ac372e994e.md) for model, cooperativity and kinetic interpretations.

Preserve the equilibrium definition and assay orientation for every binding constant. For compatible measurements, alpha = Kd(binary)/Kd(ternary conditional on the other partner) is dimensionless; define which partner is immobilized or precomplexed and its concentration. Do not divide unrelated constructs or fit modes. Alpha greater than one describes positive cooperativity, not a universal requirement for degradation; affinity, cooperativity and dissociation kinetics are distinct properties. Do not transfer one target–E3 series' correlations as a universal rate law. For a justified single-exponential dissociation, half-life = ln(2)/koff and residence time = 1/koff; neither equals the cellular degradation half-life.

Read [response and controls](../../../../references/guide-b0f8f4aa4c96e193.md) when interpreting dose/time data. Report DC50 with its source definition, units, time and assay; definitions based on absolute 50% depletion and on half the fitted maximal response differ. Keep Dmax, tested dose range, fitted versus observed extrema, initial degradation rate, residual abundance, recovery/washout and uncertainty separate. Preserve censoring or undefined DC50 when the stated threshold was not reached. Never use a single time point to infer a degradation rate. Hook effects depend on modality, equilibrium, cooperativity, concentration range and cellular context; neither their presence nor absence is a universal categorical test for degrader identity.

Reconcile disagreements using the cheapest discriminating evidence already available: identity/context checks; orthogonal abundance detection; reporter-only and viability controls; target/recruiter expression or genetic perturbation; competition with parental ligands; and appropriate proteasome, E1 or neddylation controls for the proposed pathway. A rescue or inhibitor control can itself alter cell state or protein turnover. Missing controls limit claims; they do not forbid a useful bounded review. Separate transcriptional suppression, general toxicity, assay interference and target synthesis/turnover from direct induced degradation.

Return a compact claim–observation–context–alternative–next-test table, strongest supported mechanism level and unresolved bridges. Route artifact collection to [ternary-complex-evidence-intake](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/chemical-analysis/ternary-complex-evidence-intake/SKILL.md) only if that path is available; resolve the stable id from the catalog otherwise. Use the canonical docking, MD, assay, binding-kinetics, target-engagement and PLM skills linked in [public source metadata](../../../../citations/by-skill/induced-proximity-evidence-review.md) for their respective artifacts.

Staged documentary skill; no native, measured agent or biological validation.

## Release-sensitive applicability review (2026-11-29)

For ChEMBL37-era records, inspect ACTIVITIES.MODALITY before pooling data: targeted-protein-degradation observations are not automatically binary-binding affinities. Preserve endpoint, construct, assay context and source IDs even when a modality flag is present; a missing flag is not proof of no degradation mechanism. Reconcile tautomer/compound merges against the frozen prior release and keep the crosswalk, because record counts and apparent duplicates can change after curation. Check queries using deprecated CURATION_LOOKUP, PROTEIN_CLASS_SYNONYMS, CELL_DICTIONARY.CL_LINCS_ID or ASSAYS.CURATED_BY against the actual schema. The announcement's prose and displayed field count are inconsistent, so this is an identified-item list, not an exhaustive schema migration. Historical releases remain valid frozen cohorts when declared.

Sources: [official source 1](https://chembl.blogspot.com/2026/05/chembl-37-is-here-bigger-cleaner-and.html) · [official source 2](https://www.ebi.ac.uk/chembl/api/data/status.json)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/induced-proximity-evidence-review.md)
