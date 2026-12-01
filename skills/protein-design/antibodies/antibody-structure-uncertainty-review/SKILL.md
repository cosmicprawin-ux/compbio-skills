---
name: antibody-structure-uncertainty-review
description: "Use when preparing antibody/nanobody structure prediction inputs or reviewing CDR confidence and structure comparisons without conflating confidence fields."
---

# Antibody and nanobody model review

Record exact mature variable-domain sequences, correct H/L pairing or VHH format, constructs and prediction objective. ImmuneBuilder's antibody, nanobody and TCR predictors have different input contracts. Match sequence labels, trimming/numbering implementation, model release/weights and any relaxation step; do not assume a general structure predictor has the same behavior.

Preserve unrelaxed and relaxed structures, model seeds/ensemble membership, missing-residue maps and per-residue field definitions. Experimental B-factors, pLDDT, predicted coordinate errors and ensemble dispersion have distinct meanings. Consult the exact implementation before interpreting a PDB field; coordinate storage in the B-factor column does not identify its semantics.

The original ImmuneBuilder workflow predicts four independently trained models, selects the model closest to their aligned mean, and refines it. Their dispersion estimates prediction error under that ensemble, without establishing conformational populations. Its original antibody test used 34 nonredundant high-resolution Fvs with complete loops and excluded CDR-H3 lengths over 22 residues. Treat that as the benchmark domain, rather than a validated accuracy claim for all long loops or formats. See [ImmuneBuilder model selection, refinement and test-set Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10227038/#Sec7).

Evaluate framework, individual CDRs and VH/VL orientation separately. Define alignment atoms/regions before RMSD; a whole-domain alignment can conceal CDR-H3 error. Separate loop accuracy after framework alignment from loop self-alignment. Verify chain/residue correspondence and use common observed residues, reporting exclusions rather than silently interpolating.

For a complex model, route antigen identity, biological assembly and interface interpretation to the separate interface skill. High monomer confidence does not establish docking orientation, affinity or an epitope. A crystallographic comparison requires appropriate resolution/coverage and release-aware training exposure checks.

No ImmuneBuilder/ANARCII inference, weights, relaxation or structure accuracy benchmark was executed.

## Sources and qualified scope

Read [public source metadata](../../../../citations/by-skill/antibody-structure-uncertainty-review.md) when choosing an engine, interpreting a metric or reporting evidence. Local controls are explicitly distinguished from native model execution.

[Corrected bounded source locators](../../../../references/guide-d4a1ba37d720999c.md).

## Practical contract and result

For antigen-conditioned design, assess loop/monomer prediction, antigen-relative docking and sequence-structure consistency separately. The reviewed XML discussion at body/sec[6]/sec[1]/p[1,3] supports these boundaries; body/sec[6]/sec[3]/p[2] warns that experimental assumptions and validation designs differ. Flow matching is discussed as an investigated alternative, not evidence that an untested architecture performs better. Return the mature sequence/pairing map, per-field confidence meanings, framework/CDR/orientation comparisons and separate docking/experimental status.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/antibody-structure-uncertainty-review.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/antibody-structure-uncertainty-review.md)
