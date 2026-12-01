---
name: variant-aware-drug-response
description: "Integrate protein-variant, structural, simulation and assay evidence for compound-specific sensitivity or resistance while separating mapping, mechanism hypotheses and observed response."
---

# Review variant-aware drug response

Use when asking whether a protein change affects response to a specified compound. Reuse existing sequence/reference mapping, chemical identity and assay reconciliation procedures. This skill connects their conclusions; it does not predict a clinical treatment or implement a resistance model.

## Establish the comparison

Define compound/form, species, target reference/isoform, assayed construct, complete background sequence or mutation set, and biological context. Map reference residues before joining predictions, structures and measurements. A gene symbol and mutation string alone may not identify the tested object. Preserve fusion proteins, engineered constructs and combination therapies.

Specify comparator: mutant versus the same background without the tested change, single versus compound mutant, or matched reference cells. For multiple changes retain known cis/trans or haplotype context; two variants observed in one sample are not automatically one mutant protein. Unknown phase blocks a compound-mutant conclusion without discarding valid single-variant evidence.

## Keep evidence layers distinct

Label mapping, predicted sequence/structural effect, direct biochemical result, cellular engagement, drug-response phenotype, and curated interpretation separately. A PLM likelihood score, pathogenicity label or folding-stability prediction is not a drug-specific resistance measurement. Preserve actual conditioning and any sum-of-single-score approximation; do not infer multi-mutant epistasis from it.

For observed comparisons pin endpoint and definition, units/censoring, concentration range, exposure, assay matrix, target abundance and replicate structure. Compare compatible endpoints within matched conditions. Enzyme IC50, binding Kd, growth/viability IC50, antibiotic selection fitness and clinical response are different quantities. Never convert all of them into one universal resistance label or average them as affinity.

Keep exact values, lower/upper bounds and missingness. A fold change can be reported with its comparator and uncertainty without imposing a universal clinical resistance cutoff. A case lacking evidence of sensitivity need not establish acquired resistance: preserve the source's direction and classification.

## Interpret possible mechanisms

Consider direct binding/covalent-contact changes, altered conformational populations or access pathways, catalytic function, abundance/stability, and cellular uptake/efflux/metabolism or bypass pathways when supported. Distinguish on-target molecular hypotheses from off-target/context explanations.

A static mutant structure, good global RMSD or no local clash cannot rule out an altered binding-competent ensemble. Conversely, a changed pocket or allosteric network is a hypothesis until linked to appropriate response evidence. The KRAS paper's TypeI/II terms are study-specific; do not confuse them with kinase inhibitor classes. Keep conformational sampling, model uncertainty, chemical state and assay limitations visible. A reported covalent efficiency k_inact/K_I does not separately identify the reversible-affinity and chemical-reaction contributions. Treat the cited ABL1 simulation preprint as a conceptual example; its written setup has inconsistent units and restraint terminology that require original code or author clarification before reproducing it.

Use orthogonal biochemical, engagement and cellular evidence to decide what is supported or contradicted. A rescue/perturbation can strengthen an argument but may change expression or cell state. Keep discrepancies rather than silently selecting the most favorable model. Do not extrapolate an inhibitor-specific result to all compounds against that target.

## Return a scoped result

Provide: complete variant/background mapping; compound and comparator; evidence table with endpoint/conditions, effect direction and uncertainty; mechanistic hypotheses and alternatives; source agreement/conflicts; classification source and next useful check.

Use local statuses such as mapping-unresolved, response-evidence-only, mechanism-hypothesis, or convergent-evidence. These are research review dispositions, not clinical or regulatory classifications. Transfer claims only at the supported species/construct/drug/context scope.

[Decision examples and evidence roles](../../../../references/guide-11d5c0bac02c8fd3.md) · [Portable intake](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/chemical-analysis/variant-drug-evidence-intake/SKILL.md) · [public source metadata](../../../../citations/by-skill/variant-aware-drug-response.md) · [public source metadata](../../../../citations/by-skill/variant-aware-drug-response.md).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/variant-aware-drug-response.md)
