---
name: antibody-numbering-domain-mapping
description: "Use when mapping antibody or nanobody sequences to numbering schemes, CDRs and observed structure residues while preserving chain pairing and missing positions."
---

# Antibody numbering and variable-domain mapping

Start with exact supplied sequence, molecule format, chain identity/pairing source and domain boundaries. Distinguish a paired Fv, an H-only VHH, full IgG and linked scFv. Split domains with an explicit method before treating full chains as variable regions. Do not invent a light partner or infer biological pairing solely from adjacent records.

Choose and record the numbering engine/version, scheme, model mode, confidence/error, query start/end and input trimming. IMGT, Kabat, Chothia, Martin and AHo positions are not interchangeable. Use a version-matched CDR definition independently from numbering; a numeric interval without its scheme is incomplete.

Preserve original gapped numbering and insertion codes. Declare query-boundary semantics independently for each engine. In the [inspected ANARCII runner](https://github.com/oxpig/ANARCII/blob/785a1319d35478995a2acfa06805f5c004fa79b8/src/anarcii/inference/model_runner.py), query_start and query_end are zero-based first/last numbered residue indices, with an inclusive end after terminal fill adjustments. The legacy-output adapter forwards these fields without changing the endpoint. Do not assume an ANARCI-style container implies identical slice conventions. Reconstruct the nongap domain sequence and verify it against the original input span before accepting any conversion. When adapting an engine output, map each nongap residue back to the exact input sequence/query span, then keep a normalized table of sequence index, numbered position/insertion, residue and CDR/framework assignment. A PDB author residue number is not IMGT truth. Preserve unusual insertion ordering emitted by the scheme rather than sorting it lexicographically.

Map that table to the deposition's entity sequence, label asym/sequence IDs, author IDs and insertion codes. Report missing coordinates without shifting all downstream positions. Resolve substitutions, alternate conformers and engineered tags explicitly. Reject duplicate keys, identity disagreement or unknown scheme/domain assignment.

For a new or rare format, inspect confidence and plausible-but-wrong annotation. A numbering result is not proof of antibody identity, antigen specificity or binding. Check the selected numbering release's Python/model requirements and raw output schema. A normalized-row contract does not parse arbitrary gapped ANARCII output; preserve a documented adapter and inspect biological residue/domain mapping separately.

## Sources and qualified scope

Read [public source metadata](../../../../citations/by-skill/antibody-numbering-domain-mapping.md) when choosing an engine, interpreting a metric or reporting evidence. Local controls are explicitly distinguished from native model execution.

Return a normalized nongap numbering/domain table and a coordinate-map table, preserving missing positions and scheme-specific insertion order. Existing 1FVC mapping covers two crystal Fv copies, not two independent sequences or an antigen complex. The local checker expects normalized rows; raw gapped ANARCII output needs explicit adaptation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/antibody-numbering-domain-mapping.md)
