---
name: sequence-variant-modification-mapping
description: "Map versioned protein variants and modification annotations to experimental residue identities while validating reference alleles, isoforms, ranges and coordinate coverage."
---

# Map sequence variants and modifications to a structure

1. Pin the accession, isoform, sequence and annotation versions. Verify the expected reference residue or range before applying each substitution, deletion or insertion. Preserve author numbering, insertion codes and chain identities in the structure mapping.
2. Use an explicit sequence-to-structure map such as residue-level SIFTS. Check agreement among the annotation reference, mapped sequence and deposited residue identity. Retain uncovered positions, engineered substitutions and ambiguous alternatives as separate statuses.
3. Preserve natural-variant, mutagenesis and modification annotation types and their evidence records. A canonical modification annotation identifies a reported protein site. Determine the deposited chemical state from the coordinate record when discussing the experimental model.
4. Write an audit table carrying reference position, reference residue, alternative sequence or modification, chain, author residue identity, observed status and coordinate residue name. Test reference mismatches, numbering offsets and insertion-code identity. Functional or clinical interpretations require the relevant independent evidence.

## Additional decision checks

- For mutation folding versus binding/conformational cycles, read [Mutation folding versus binding/conformational cycles](../../../../references/guide-2b74ddae1c1b9ce8.md). Declare whether the cycle concerns folding, ligand binding, association or two folded conformations.
- For glycan/ptm/metal connectivity to usable simulation parameters, read [public source metadata](../../../../citations/by-skill/sequence-variant-modification-mapping.md). Carry deposited glycan/PTM/metal/covalent connectivity through atom mapping before choosing an engine parameter model.
- For annotation and variant batch validation, read [public source metadata](../../../../citations/by-skill/sequence-variant-modification-mapping.md). Keep accession/isoform/release, reference allele, annotation evidence and coordinate mapping in every batch row.

Return annotation/reference/coordinate status separately for every variant or modification. If the next task is simulation, carry deposited connectivity into a separate parameter-coverage assessment; a valid residue map or connection graph does not establish force-field support. Predicted mutant structures and activity/gel observations also do not become measured folding free energy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/sequence-variant-modification-mapping.md)
