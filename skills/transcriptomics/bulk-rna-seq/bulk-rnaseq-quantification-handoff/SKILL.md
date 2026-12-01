---
name: bulk-rnaseq-quantification-handoff
description: "Run and audit transcript quantification, retain fractional estimated counts and construct a complete gene-level handoff with representation metadata."
---

# Bulk RNA-seq transcript and gene quantification handoff

Use after read/library and reference checks pass. Keep sample identity and biological design separate from read mechanics; multiple transcripts, mates or2000 fragments do not create biological replication.

1. Freeze quantifier/version, read role/protocol evidence, exact reference/index, command, mapping options and bias settings. Version-match the manual. The executed Salmon is1.10.3; captured Salmon2.0 web documentation is context only. Preserve quant.sf, cmd_info.json, auxiliary mapping/library metadata, logs and raw file hashes [salmon-command].
2. Distinguish Name, Length, EffectiveLength, TPM and NumReads [salmon-names, salmon-effective]. NumReads is an estimated allocation under mapping ambiguity, not an observed integer assignment count. Do not round fractional estimates into raw counts or use TPM/CPM/log values as count input. Preserve quantification and effective-length information for a supported downstream importer; a plain gene sum is an audit/export, not a substitute for transcript-aware inference.
3. Require exact unique transcript identities and complete tx2gene coverage from the chosen annotation. Sum estimated NumReads only under an explicit representation label; retain zero-count transcripts, transcript/gene mapping, total conservation, unmapped policies and feature filters. Duplicate/conflicting mappings, missing/extra IDs, invalid lengths and nonfinite/negative counts are errors. Mapping and coverage are local strict gates.
4. Review processed/mapped fragments, native library selection versus observed orientation and the assay assumptions. Record ambiguity and selected bias options. Its100% mapping is a constructed mechanics result, not an accuracy benchmark.
5. Export per-sample original transcript output, reference/index manifest, mapping table, estimated gene-count audit, abundance/effective length, native QC/library evidence and explicit count representation to the differential-expression skill. Choose a supported tximport/tximeta-style import appropriate to the downstream method and keep sample/group design intact; no native tximport execution is claimed here.
6. If an alignment/count route is required, distinguish native STAR/featureCounts from documentation-only alternatives. featureCounts assigns alignment overlaps under its own feature/meta-feature and overlap policies [featurecounts-purpose, featurecounts-groups]; output is not interchangeable with Salmon allocation. Record the assignment mode and representation explicitly. nf-core3.28.0 documents multiple routes and a HiSAT2 route with no quantification [nfcore-scope, nfcore-route-limit]. No STAR, featureCounts, MultiQC or nf-core run was executed in this procedure.

Estimated allocations among shared-sequence transcripts need not reproduce a generating count assignment. Validate exact reference/mapping/representation scope and distinguish deterministic arithmetic controls from independent biological replication or DE accuracy.

Evidence and source locators: [public source metadata](../../../../citations/by-skill/bulk-rnaseq-quantification-handoff.md).

## Practical result and retained limits

Matching allocations therefore do not validate auto library/protocol determination. Preserve both selected and observed orientation fields. Return fractional NumReads, effective lengths, complete tx2gene coverage, total-conserving audit and the original native metadata/QC sidecars.

## Quantifier migration boundary

Retain the qualified Salmon1.10.3 outputs as their own immutable versioned cohort. For an intentional2.x migration, build a new compatible index and pin mapping, pairing, bias and inferential-replicate settings. Salmon2.12.0 (2026-11-19) removes --online, changes small-dovetail pairing and fixes --posBias effective lengths, so equal inputs/seeds do not promise identical transcript allocations. Compare keyed NumReads/effective lengths and downstream length handling before combining results across versions. [Official release notes](https://github.com/COMBINE-lab/salmon/releases/tag/v2.12.0).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-quantification-handoff.md)
