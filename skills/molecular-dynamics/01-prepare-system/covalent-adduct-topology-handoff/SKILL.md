---
name: covalent-adduct-topology-handoff
description: "Specify product chemistry, atom mapping, boundary charges and cross-link parameters for a covalently attached ligand or cofactor before native topology construction."
---

# Covalent-adduct topology handoff

Start from a supported product-state graph and evidence for the attachment. A short contact, docking pose or PDB LINK record alone cannot specify reaction product bond orders, hydrogens or charge.

This skill documents a fixed product state; it does not predict the reaction or provide arbitrary adduct parameters.

1. Preserve reactant/reference and product identities separately. Map retained atoms by stable source IDs, not a coincident atom order.
   Record all bond additions, deletions and order changes; transferred/deleted hydrogens; leaving groups; stereochemistry; protonation/tautomer changes; and the full product formal-charge target.
   Explicitly account for atoms no longer present rather than silently dropping them.
2. Decide whether the product is represented by a single modified-residue library or multiple linked residues/patches. Record exact attachment atom names, connection valences and residue boundaries.
   Boundaries are bookkeeping: they must not restore a deleted proton or leave an unphysical open valence.
   Polymer head/tail connections, an inter-residue sidechain cross-link and metal coordination need distinct treatment.
3. Prefer an exact published product/residue definition compatible with the selected protein/cofactor force field when available. Verify its chemical state, termini and linkage context.
   Otherwise prepare a custom development specification with a chemically complete capped model, explicit cap-to-product map, charge constraints and boundary types.
   The Amber GFP example illustrates polymer embedding; its CRO charge, atom-type edits and ff14SB load order are example-specific.

Read [boundary and parameter decisions](../../../../references/guide-38cf4dd06711163a.md).
4. Assign charges to the declared product/boundary model. Do not append independently charged free ligand and free residue templates and retain their original charges automatically.
   Preserve cap removal/redistribution or fitted constraints as explicit transformations.
   Validate the complete retained product charge after embedding; individual residue charge targets must follow the chosen library scheme.
   Use [RESP provenance](../../../small-molecules/parameters/resp-charge-provenance/SKILL.md) when RESP is proposed and [GAFF2](../../../small-molecules/parameters/gaff2-ligand-parameterization/SKILL.md) only for appropriate organic fragments, not as automatic adduct certification.
5. Enumerate all new or changed bond, angle, proper/improper torsion and nonbonded exclusion/1–4 terms across each boundary. Inspect parameter provenance, penalties, load order and overridden terms.
   An explicit cross-link bond command cannot supply missing torsions or correct charges. Reject unresolved ATTN/missing terms; analogous terms require scientific review even when all terms load.
6. Deliver product graph and transformation ledger, atom/cap maps, state/charge evidence, exact libraries/patches/parameter hashes, linkage definitions, cross-boundary term coverage and unresolved alternatives.
   Mark eligible for native verification only within the documented chemistry; absent product identity, atom mapping or supported parameters blocks the handoff.

Future authorized native verification must read the written full topology back to the approved product graph, including H count, stereochemistry, linkage multiplicity, total charge, exclusions and force-field conventions.

Inspect exact term assignments and minimization status.

A finite energy or cycle-limited minimization does not establish convergence, reaction energetics, equilibrium behavior or adduct force-field accuracy.

Follow [complete-complex compatibility](../complete-complex-parameter-compatibility/SKILL.md) for assembly/water/ion construction.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/covalent-adduct-topology-handoff.md)
