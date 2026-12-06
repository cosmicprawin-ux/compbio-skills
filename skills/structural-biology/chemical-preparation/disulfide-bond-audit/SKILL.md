---
name: disulfide-bond-audit
description: "Reconcile declared protein disulfide connectivity with explicit sulfur coordinates before structure curation or topology preparation."
---

# Audit deposited disulfide bonds

1. Start with the source mmCIF and selected model. Read the disulfide connection records. Resolve each partner to its atom using label and author chain and residue IDs, insertion code and alternate-location fields. Preserve interchain links and require a unique partner after applying the documented alternate selection.
2. Check the connection symmetry before using a Cartesian distance. For crystal mates, use the deposited symmetry operator and cell translation explicitly or report unresolved. Preserve the deposited record and flag mismatched names, missing sulfur, ambiguous coordinates or conflicting partners.
3. Compare the measured SG distance with the reported value where present. Record unassigned short SG contacts separately as candidates. Geometry alone cannot establish connectivity for an unannotated redox state or conformational mixture.
4. Hand off the validated pair list, unresolved partners and model and assembly selection. If building an MD topology later, verify the chosen engine's cysteine naming and actual S–S bond in the output topology.

## Applicable decision details

Choose alternate partners as one coherent conformer and apply any crystallographic symmetry before interpreting a connection distance; do not combine exclusive alternate sulfur coordinates. Report unresolved symmetry/annotation separately while retaining any supported partial audit. Zero cysteine/zero deposited bonds, as in the ubiquitin control, is a valid negative result.

An unassigned short sulfur contact remains a candidate, not a proven new disulfide or redox-state assignment.

Three deposited pairs each in1CRN/1EJG plus zero-cysteine1UBQ and missing/ambiguous/crystal-mate negatives; unsupported symmetry remains unresolved, not resolved by close geometry.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/disulfide-bond-audit.md)
