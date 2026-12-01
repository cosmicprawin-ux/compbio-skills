---
name: rosetta-flexpepdock-workflow
description: "Prepare a FlexPepDock protein-peptide refinement or a separate global-search handoff with explicit peptide roles and starting-pose assumptions."
---

# Rosetta FlexPepDock peptide refinement

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Receptor and peptide chains with mapped sequences/termini, initial relative pose, fixed/movable regions and scorefunction/protocol settings.

1. Identify receptor and peptide roles, chain breaks, termini and modified residues; validate a cleaned starting complex with explicit mappings.
2. Choose local refinement near a known site versus a separate global search such as PIPER-FlexPepDock; do not label local pep_refine as de novo site discovery.
3. Use the versioned Rosetta executable/protocol in a new output directory with seeds and decoy counts preserved.
4. Pair each peptide pose with its native score row; assess contacts, clashes and chain-mapped peptide/interface metrics in a declared receptor fit frame.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/rosetta-flexpepdock-workflow.md) for architecture, release differences, examples and the tested boundary.

For any coordinate comparison, bind receptor-fit selection, peptide atom mapping and RMSD units. Single-pose minimization/readback is distinct from blind docking or global search; omitted calcium, solvent or receptor-state context limits physical interpretation. No pose score or runtime check establishes binding affinity. Supply and identify the native reference for accuracy claims: the documented FlexPepDock fallback uses the starting structure as reference when native is absent, and PIPER can use a top-scoring model. RMSD to those defaults measures structural agreement, not experimental pose recovery.

## Additional decision checks

- For peptide search versus known-site refinement, read [public source metadata](../../../../citations/by-skill/rosetta-flexpepdock-workflow.md). Declare receptor/peptide roles, construct, termini/modifications, initial relative pose and known-site/restraint information.

These checks preserve the original native/evidence scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rosetta-flexpepdock-workflow.md)
