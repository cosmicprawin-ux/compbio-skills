---
name: reference-variant-protein-mapping
description: "Audit genome, transcript, protein and allele identifier mappings with reference versions and residue checks."
---

# Reference Variant Protein Mapping

Use when joining nucleotide variants to transcripts/proteins, comparing HGVS strings or mapping mutations to structures/assays. RefSeq and UniProt identifiers provide references; gene symbols and coordinate numbers alone do not identify the same molecular object.

Require reference sequence accession/version, genome assembly and patch where relevant, transcript accession/version, strand, coordinate convention and normalized alleles. For protein mappings require protein accession/isoform/version, residue numbering convention, reference amino acid and local sequence validation. Mature peptide numbering, initiator removal, engineered constructs, tags, unresolved residues and structure author numbering can differ from full precursor numbering. Align actual construct sequences before asserting equivalent mutation positions.

HGVS expressions are reference-dependent descriptions. Record reference sequence and normalization convention; protein-only descriptions can correspond to multiple nucleotide alleles. A matching rs identifier is not enough to establish the same alternate allele, assembly placement or current merged/deprecated record. Inspect dbSNP placement/allele context and any merge history. Allele Registry identifiers aid canonical identity across references, but a shell landing page here is not validated API documentation.

Resolve mappings as exact / equivalent-under-declared-normalization / candidate / one-to-many / unresolved. Do not silently choose one canonical transcript to force a match. Validate reference nucleotide/amino acid before transfer; a mismatched residue blocks the positional join until the reference issue is resolved. Retain mapping-tool and reference versions plus all source identifiers.

For a structure or binding assay, carry species, isoform, construct boundaries, mutations, chain/assembly and ligand exact identity. Connect to structure and binding tracks for their modality-specific checks. Residue numbers shared across isoforms are not sufficient evidence; a database cross-reference does not by itself validate assay comparability.

Return a crosswalk with input representation, reference provenance, mapping relation, residue checks and reasons for unresolved rows. Use current documentation only for supported syntax. The synthetic offline checker demonstrates refusal of underspecified joins, not general sequence alignment, HGVS validation, liftover or chemical standardization.

Read [public source metadata](../../../../citations/by-skill/reference-variant-protein-mapping.md) for saved-document identifiers, claims, locators and coverage gaps relevant to this workflow. Documents can be archived without being fully read; the citation map identifies the selected passages actually used. Resource rights and documented APIs are snapshots, not live service tests. Use only free public access permitted for the current task.

## Applying the evidence to the requested task

Require genome/transcript context only for the requested nucleotide-to-protein or allele join. A protein-only construct/residue mapping can proceed with the authoritative protein references and validated sequence alignment; retain its limited scope and any one-to-many alternatives.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/reference-variant-protein-mapping.md)
