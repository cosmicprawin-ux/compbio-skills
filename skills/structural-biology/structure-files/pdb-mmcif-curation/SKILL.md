---
name: pdb-mmcif-curation
description: "Inspect and selectively export local PDB or mmCIF coordinates when chain namespaces, residue identifiers, alternate locations, or retained ligands and cofactors matter."
---

# Curate PDB and mmCIF coordinates

1. Preserve the source file and its digest. Inspect the actual format, deposited model numbers, chain/entity namespaces, residue numbering/insertion codes, alternate sites and intended chemical components before selecting a subset. A count of observed coordinates is not the number of deposited or expected positions; missing annotations remain unknown.
2. Resolve a requested chain against author and label identifiers separately in mmCIF. In legacy PDB, inspect segment identity when a chain label is reused. If model, chain, segment or component identity is ambiguous, return the candidate identities and ask for the relevant choice; do not create an output by silently choosing one.
3. Select intended ligand, ion and cofactor instances explicitly within the chosen model, regardless of their chain IDs. A component code alone is sufficient only when its instance is unique. Bind an instance selection to a stable inspection identity plus the unchanged source digest. A polymeric peptide partner is a polymer chain, not a non-polymer component.
4. Inspection/export may retain unresolved alternate sites and occupancies. If downstream chemistry requires one conformer, select mutually compatible alternatives jointly; never merge exclusive alternates to invent a complete site. Preserve author/label/residue mappings and flag any unsupported conformer decision.
5. Export only when requested, to a new caller-selected file in an explicitly representable format. Reopen and compare selected coordinate records/cells, intended component identities, atom counts and source/output digests. Report export success only when identity/content and unchanged-input checks actually pass. A subset does not retain all assembly, connectivity or deposition metadata; keep the original deposition for those operations. This is a procedure contract, not a bundled coordinate-export CLI.

## Release-sensitive applicability review (2026-11-29)

Keep structure accessions and chemical-component IDs in separate namespaces. Accept the full extended PDB accession (pdb_ plus eight alphanumeric characters) and preserve its mapping to a historical four-character accession where one exists; do not trim prefixes or leading zeros. CCD identifiers can have five characters, so a three-character residue-name field or regex is not a general chemical-identity contract. Choose mmCIF for records whose identifiers or contents cannot be represented in legacy PDB; if a downstream tool needs PDB, make the lossy mapping explicit and reversible. Legacy PDB remains usable for representable historical records. Announced archive-transition dates are future plans, not evidence that a transition has already happened. This review adds no new parser/export qualification.

Sources: [official source 1](https://www.rcsb.org/news/feature/67edb35096cbbd16fc52edaf) · [official source 2](https://www.wwpdb.org/news/news?year=2024) · [official source 3](https://mmcif.rcsb.org/docs/faqs/pdbx-mmcif-faq-general.html) · [official source 4](https://www.rcsb.org/docs/general-help/identifiers-in-pdb)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pdb-mmcif-curation.md)
