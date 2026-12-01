---
name: bulk-rnaseq-reference-compatibility
description: "Freeze compatible organism, assembly, annotation, transcript identifiers and index lineage before bulk RNA-seq quantification."
---

# Bulk RNA-seq reference and annotation compatibility

Use when selecting or reusing transcript FASTA, genome FASTA, annotation, indexes or transcript-to-gene maps. Establish the scientific reference contract before running a quantifier; a familiar database name or existing index is insufficient.

1. Record organism/taxon, assembly accession and patch level, annotation provider/release, gene set flavor, retrieval URL/date, actual byte hashes, transcript FASTA header policy, contig naming and decoy policy. Verify declared identities against the downloaded metadata and files; a dictionary equality test alone cannot prove provenance.
2. Choose one internally compatible reference bundle. GENCODE release history links GENCODE, assembly and Ensembl versions [gencode-release]; this is a lookup table, not permission to substitute the newest release into old analyses. GENCODE's documented contig conventions may differ from Ensembl, and GTF gene_id and transcript_id are distinct fields [gencode-contigs]. RefSeq includes curated and computational references [refseq-scope]; a RefSeq accession is not an implicit equivalence to an Ensembl/GENCODE model.
3. Preserve transcript and gene versions and mapped-back suffixes. Derive tx2gene from the actual chosen annotation/header contract, require one unambiguous gene per quantified transcript, quantify coverage and reject missing/extra/duplicate transcript identities. If a documented cross-release mapping is scientifically needed, report collisions, dropped models and changed definitions; never silently strip versions to manufacture a join [gencode-versioning, gencode-models, gencode-changing].
4. Bind the index to exact FASTA bytes, annotation/tx2gene hash, build command/version, k-mer/decoy settings, internal index metadata and output file hashes. Internal sequence/name hashes need not equal a whole-file SHA256. Validate the lineage at reuse time; a path existing is insufficient.
5. Export a reference manifest, tx2gene provenance and unresolved mismatches. Stop if species/assembly/release/identifier compatibility cannot be established.

Use official annotation/release tables only for the relationships and versions they actually record. Preserve genome assembly, annotation release and transcript/gene namespaces with each reference. A navigation page is not a complete acquired schema/manual, and this lookup task does not require downloading whole databases.

Verify actual assembly/transcript/gene grouping, source/index/map hashes and commands for the requested reference. A modeled miniature mapping or metadata unit test is not proof of biological reference compatibility.

Evidence and source locators: [public source metadata](../../../../citations/by-skill/bulk-rnaseq-reference-compatibility.md).

Return the reference/index/tx2gene manifest and exact unreconciled mismatch when compatibility is unknown. A bounded lookup or provenance audit remains useful without a whole-database download; the three-transcript SYN reference qualifies modeled lineage mechanics rather than real human assembly compatibility.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-reference-compatibility.md)
