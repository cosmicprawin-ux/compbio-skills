---
name: biopython-fasta-mapping
description: "Map a deposited protein chain to its public FASTA while preserving mmCIF label positions, author residue numbers, insertion codes, and unobserved residues. Use for numbering or missing-residue checks on archived protein structures."
---

# Biopython and FASTA mapping

1. Identify the PDB entry, polymer entity, model, and label chain. Record the corresponding author chain. Compare the complete reference FASTA with the canonical deposited polymer sequence and verify that the sequence scheme covers its positions.
2. Join the selected polymer chain using `_pdbx_poly_seq_scheme.asym_id` with `_atom_site.label_asym_id` and the corresponding `seq_id`/`label_seq_id`, retaining the selected model. A label sequence number alone can occur in several chains. Preserve the author residue key `(auth_asym_id, auth_seq_id, insertion_code)` alongside the label position. For unobserved residues, use `_pdbx_unobs_or_zero_occ_residues` to recover the author key when the scheme lacks its author field.
3. Check coordinate membership for the selected model independently using Biopython's author and label parsing modes. Retain the unobserved/zero-occupancy record's model and occupancy flag so a record for another model or an atom with zero occupancy does not silently redefine observed membership. A bare author number can identify multiple residues when insertion codes are present.
4. Export a residue map, the complete deposited FASTA, and a separate FASTA containing residues with coordinates. Each row of the map retains its original deposited position. Follow the [public source metadata](../../../../citations/by-skill/biopython-fasta-mapping.md) for the tested 1HCK case and scope.

## Additional decision checks

- For construct/isoform/tag-aware mapping, read [public source metadata](../../../../citations/by-skill/biopython-fasta-mapping.md). Build an explicit construct-to-canonical-to-coordinate map for each isoform, tag, fusion and mutation.

For constructs, tags, fusions and isoforms, preserve the explicit construct→canonical→coordinate crosswalk instead of shifting all downstream positions. Keep deposited author keys and missing positions intact. The retained 1HCK profile has four unobserved residues; its controlled 35 versus 35A insertion demonstrates distinct identity, not broad validation of nonstandard or alternate monomers.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/biopython-fasta-mapping.md)
