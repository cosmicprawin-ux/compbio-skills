---
name: protease-digest-peptide-mapping
description: "Generate sequence-rule protease digests with missed cleavages, auditable peptide coordinates and ambiguity-aware mapping to pinned protein sequences."
---

# Review protease digestion and peptide mapping

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Pin the protein sequence, accession, isoform and residue numbering. Record sequence modifications, unknown residues and whether the experimental construct differs from the reference. Use the stated protease and cleavage rule with explicit context exceptions.
2. Generate peptide intervals and missed-cleavage products using the same coordinate convention throughout. A basic trypsin-like model cleaves after K/R unless followed by P. Document that model's scope when extended sequence exceptions, modifications or accessibility are unresolved.
3. Preserve every mapping of an observed peptide to the supplied sequence set. Repeated sequences, isoforms and shared peptides require explicit mapping alternatives. Calculate mass using the declared isotopic convention, terminal chemistry and modifications. Distinguish neutral mass from charge-state m/z.
4. Check complete-digest reconstruction, interval coverage, missed-cleavage counts and a repeated-peptide control. Report length or mass filters together with their effect on coverage. Experimental identification additionally needs the search, score, modification and false-discovery evidence.

## Practical result and retained limits

Return all peptide intervals/mapping alternatives, cleavage exceptions, missed-cleavage count and filtered coverage. Keep average-residue-plus-terminal-water mass conventions distinct from monoisotopic m/z. Arithmetic sequence reconstruction is not experimental peptide identification.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protease-digest-peptide-mapping.md)
