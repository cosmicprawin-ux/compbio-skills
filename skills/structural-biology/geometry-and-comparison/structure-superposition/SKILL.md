---
name: structure-superposition
description: "Superpose matched protein residues and quantify how fitted and held-out regions differ across experimental structures."
---

# Compare structures with an explicit fit

1. Bind experimental accessions, model and chain namespace before selecting atoms. Map residue identities and insertion codes, and record unmatched positions. Use a checked sequence alignment when author numbering differs.
2. Choose the fit atoms and the measured atoms explicitly. Apply one fitted transform to the held-out region before reporting its RMSD. Record coverage and units alongside every RMSD.
3. Use a rigid-transform control to verify the fit and reject chain substitutions or residue identity conflicts before comparing structural states.

## Applicable decision details

Measure a held-out region after the single declared anchor fit; refitting that region would replace the question. Preserve both fit coverage and measured coverage, including unmatched/insertion-coded residues. The calmodulin illustrative case's small N-lobe fit and large held-out C-lobe displacement coexist legitimately in one frame; a global-fit RMSD is another explicitly labeled metric. Chain-namespace substitutions must remain rejected rather than being repaired by a visually favorable superposition.

State atom/residue correspondence, fit region and held-out comparison region explicitly. Regional fit/displacement and whole-structure alignment answer different questions; rigid-transform or mapping consistency is not biological equivalence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/structure-superposition.md)
