---
name: antibody-antigen-interface-audit
description: "Use when distinguishing antibody-antigen interfaces from VH/VL or crystal contacts and assessing residue-level complex evidence."
---

# Antibody-antigen interface evidence

Require documented roles and construct identities for heavy/light domains and antigen chains. Trace those roles to deposition metadata or a declared prediction input. Supplied role assertions need biological verification; geometry alone does not assign antigen identity. VH/VL contact is not an antigen interface.

Select the biological assembly and relevant model/chain copies before computing contacts. Separate crystal neighbors from biological partners; retain symmetry transformations and entity-to-instance mapping. Distinct copies of one antibody in an asymmetric unit do not create independent sequence examples.

Define atom selection, distance units/cutoff, hydrogen handling, missing side chains, alternate locations and CDR scheme. A C-alpha proximity map is a coarse geometric control, not an all-atom paratope or energetic interaction map. Buried area, hydrogen bonds and salt bridges require their own stated definitions and prepared structures.

Map putative interface residues back to exact input positions and preserve antigen sequence/variant/glycosylation context. Distinguish predicted interface, experimentally determined complex, mutational binding evidence and cellular function. A docked orientation or contact count cannot establish affinity, neutralization or specificity.

The public illustrative case 1FVC contains two Fv copies with light/heavy variable domains and no antigen participant. Its VH/VL C-alpha contacts provide a negative control against falsely reporting an antigen interface.

## Sources and qualified scope

Read [public source metadata](../../../../citations/by-skill/antibody-antigen-interface-audit.md) when choosing an engine, interpreting a metric or reporting evidence. Local controls are explicitly distinguished from native model execution.

## Practical contract and result

For the retained 1FVC control, 457 protein C-alpha sites were mapped; light chain C lacks terminal label_seq_id 109. Keep that missing-position receipt and the two crystal copies separate from sequence independence. Return the chain-role/assembly map, contact definition, residue-level contact table and the evidence class for each interpretation. No native antigen-bound docking or affinity benchmark is supplied.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/antibody-antigen-interface-audit.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/antibody-antigen-interface-audit.md)
