---
name: afdb-confidence-review
description: "Review accession, sequence coverage, local confidence, and available predicted aligned error for a deposited AlphaFold DB monomer."
---

# AlphaFold DB confidence review

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

- Resolve the accession and fragment from the prediction record. Save the exact release, sequence bounds, model ID, and advertised file URLs.
- When matching coordinates are available, compare the observed sequence and coverage with the prediction metadata. Extract one pLDDT score per residue from the Cα temperature-factor field in the AFDB model. Report the local scores as model confidence. Experimental PDB temperature factors use a different definition.
- When the matching PAE JSON is available, validate the ordered residue count, matrix shape, and units. PAE is directed, with one residue as the alignment reference. Preserve the row and column convention and avoid interpreting local pLDDT as confidence in relative domain placement.
- If a file cannot be retrieved, label the result with the available evidence. Record the HTTP result and model version so that a later file check can use the same release.

## Practical contract and result

Report accession/fragment/release/coverage with separate metadata, coordinates and PAE availability. Preserve actual access failures and unsupported readbacks. A global reported confidence mean cannot be fabricated into per-residue confidence or a native PAE map.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/afdb-confidence-review.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/afdb-confidence-review.md)
