---
name: integrative-structure-model-review
description: "Assess integrative structural models using representation, heterogeneous evidence, sampling completeness and genuinely unused validation."
---

New scoped capability; related existing ensemble/backcalculation procedures remain unchanged.

Use for combined structural evidence such as EM, XL-MS, SAXS, NMR or other restraints; it does not run a universal integrative-modeling engine.

Record constructs, stoichiometry, sample conditions and each dataset's role in representation, scoring, sampling, filtering or untouched validation. Do not pool incompatible species/states merely to increase restraint counts. Match representation detail/rigidity to the information and model question; a wrong hard representation may exclude the correct solution (RI-INT-01).

Specify observable-specific forward/noise models and ambiguity/state handling. An uncertainty ensemble of alternative admissible models is different from a physical mixture that jointly explains measurements (RI-INT-02). A good fit to sparse averages does not establish unique states, populations or atomic detail.

Review independent-run/cluster sampling precision, ensemble/feature precision, fit to used data and fit to unused data separately (RI-INT-03). A dataset used to guide representation, tune a score, select/filter models or choose hyperparameters cannot simultaneously supply independent validation of that choice. Report regional rather than only global uncertainty.

If no good-scoring model is found, audit the inputs/forward model, representation and sampling before blaming an experiment. If multiple distinct models fit, retain ambiguity and specify what evidence could discriminate them (RI-INT-04). Preserve excluded data with reasons. Return an evidence-role table, assumptions, sampling/precision report, used/unused-fit report and limitations.

Source-era examples are not current universal thresholds.

Read [source-located decisions](../../../../references/guide-786ae0005d4e3f7f.md) for supporting passages, versions and limits.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/integrative-structure-model-review.md)
