---
name: nonstandard-residue-parameterization
description: "Resolve supported PTM, glycan and noncanonical-residue parameter branches with explicit chemical state, polymer linkage, charge and parent-force-field compatibility."
---

# Nonstandard-residue parameterization

Use for retained chemistry that lacks a verified standard residue definition. First establish exact graph, stereochemistry, protonation/tautomer, termini and all covalent links. A residue name is an identifier, not proof of parameter coverage.

1. Classify the problem: exact supported modified residue; carbohydrate/glycoprotein; new organic polymer residue; covalent adduct; or metal-centered site. Use [focused branches](../../../../references/guide-4981834a32a289ba.md) to avoid applying an isolated-ligand method to every category.
   Route metals to [metal intake](../metal-site-parameterization-intake/SKILL.md), and product cross-links to [adduct handoff](../covalent-adduct-topology-handoff/SKILL.md).
2. Search the exact installed or proposed parameter release for a matching chemical state and linkage context. Record residue/atom name mapping, library/parameter filenames, versions/hashes and source publication. Match graph, charge and stereochemistry, not just three-letter labels. Treat absent coordinates separately from absent parameters; completing a residue is a modeled structural transformation.
3. For an exact supported PTM, retain the library's protonation/terminal context and protein-family contract. Amber 2026 documents phosaa14SB/phosaa19SB and selected modAA libraries; their presence in that manual does not prove availability in a different installed release.
   For a new residue, specify a complete capped charge-development model and explicit embedding boundaries before fitting; use the adduct handoff for cap/charge/connection decisions.
4. Audit the parent force-field conventions and each junction. For ff19SB, explicitly choose the CX/ff14SB-like or XC/CMAP route described on manual pp35–36; avoid accidental missing or double backbone terms. Retain charge-model provenance, nonbonded/exclusion and 1–4 conventions. For GLYCAM, preserve version-specific linkage templates and per-term scaling; do not impose one protein scaling value globally.
5. Return a supported-match decision or an unresolved development specification. [Coverage diagnostics](../../../small-molecules/parameters/ligand-forcefield-coverage/SKILL.md) identify mismatches within a declared template set, not universal absence of parameters.

Before future authorized MD, independently read back the final linked topology's graph, charges, atom identities, junction terms and retained components. Coverage, finite energy and capped minimization establish narrower facts than chemical correctness or physical accuracy. Documentation here adds no new native parameterization or validation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/nonstandard-residue-parameterization.md)
