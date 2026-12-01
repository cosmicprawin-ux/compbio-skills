---
name: cross-linking-ms-review
description: "Review XL-MS identification/localization evidence, mapping ambiguity and geometry without transferring FDR between analysis levels."
---

# Review cross-linking mass spectrometry identifications

1. Pin the search output, database versions, cross-link chemistry and evidence at each analysis level. Distinguish cross-linked spectrum matches, peptide pairs, residue pairs and protein pairs. Apply a threshold at the level being reported and retain rejected rows and decoys.
2. Join donor and acceptor group labels within each spectrum. Validate peptide position and protein-sequence slices before mapping to reference or structure coordinates. Preserve alternate protein matches, uncertain positions, decoys, and intra- versus inter-protein assignments.
3. Review spatial consistency against the selected structure or ensemble using the stated atom convention and a chemistry-appropriate distance interpretation. Include the assembly and ambiguous mappings. Report per-model coverage and avoid treating one compatible model as proof of identification.
4. Preserve raw source records and surface format, namespace or sequence errors. Independent geometry and identification checks answer separate questions.

[OpenPepXL and residue-pair validation](https://pmc.ncbi.nlm.nih.gov/articles/PMC7710140/), [FDR levels in xiFDR](https://github.com/Rappsilber-Laboratory/xifdr)

## Applying the evidence to the requested task

Control/report identification FDR at the actual spectrum, peptide-pair, residue-pair or protein-pair level; CSM FDR does not transfer after collapsing rows. Keep localization uncertainty and sparse-decoy/self-versus-heteromer search-space limitations separate; historical thresholds are not universal.

Before assigning a self-link to one chain, inspect construct numbering, oligomer/sample state and multiple-copy alternatives. Preserve ambiguous sites rather than selecting the geometry that fits best. Linker chemistry, reactive groups, atom-distance convention and a restraint/noise interpretation matter; spacer length alone is not a Cα cutoff.

Return mapping alternatives and geometry coverage for the declared partial task even if identification evidence is incomplete. Compatible geometry does not establish identification; a violation can reflect sample/state or mapping mismatch.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/cross-linking-ms-review.md)
