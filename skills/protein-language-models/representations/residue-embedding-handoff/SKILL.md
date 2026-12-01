---
name: residue-embedding-handoff
description: "Check an existing per-residue embedding file against exact FASTA identity, model and layer, position order, feature dimensions and exported metadata."
---

# Verify a residue embedding handoff

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Bind the requested accession and isoform to the exact FASTA digest and normalized sequence hash, then match the producing run receipt. Compare the checkpoint, layer, dtype and expected handling of special tokens.
2. Check position indices and any trimmed-residue mapping against the input sequence. Reopen the array, confirm the expected rows and width, and verify finite values. When a pooled array is included, check its reduction convention from the selected residue rows.
3. Keep the verified file and output digest, provenance and position metadata together. Stop on a different accession, layer, sequence or position map even if shapes happen to match.

## Practical contract and result

The retained P00918 handoff is ESM-2 650M layer 33 with 260 x 1280 residue features, ordered positions and pooled-vector readback. Wrong accession, shifted positions and wrong layer were rejected. These dimensions are illustrative case-specific; determine expected length/width from each producing contract. Return the checked FASTA/accession/isoform and model/layer identities, position map, finite shape/pooling checks and file digests, preserving any unresolved provenance.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/residue-embedding-handoff.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/residue-embedding-handoff.md)
