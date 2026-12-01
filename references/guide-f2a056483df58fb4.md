<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Conditional domain decisions

These are locally authored operational interpretations of bounded primary documentation, not newly run results. Public source references are in [source metadata](../citations/by-skill/protein-domain-profile-annotation.md).

- HMMER 3.4 `--cut_ga` uses each model's GA1 (sequence) and GA2 (domain) scores for both reporting and inclusion. `--cut_tc` and `--cut_nc` mean different curated quantities; they are not synonym settings. Missing model annotations are a gap, not permission to invent thresholds. Preserve custom screening policies separately from the released database's membership claim.
- Inspect a significant aggregate sequence comparison alongside weak single-domain evidence and high bias. The HMMER tutorial describes both genuine multiple weak homologous domains and nonrandom repetitive false matches. Pfam repeat training illustrates distinct sequence/domain thresholds; its illustrative numbers are not defaults for a new family.
- Build an architecture from protein intervals and declared producer processing. Multiple members of one Pfam clan may reflect related models; several member databases mapped to one InterPro entry need not supply independent biological evidence. Raw HMMER output is not automatically equivalent to the Pfam/InterPro production pipeline. Preserve ties/overlaps that the available evidence cannot resolve.
- Before exact catalytic annotation, inspect conserved functional determinants in the correct alignment and whether the searched construct includes the required domains. A missing residue in a low-confidence/unaligned region is uncertainty, not a confirmed catalytic loss. Conservation in a supplied alignment is descriptive evidence: use the existing query-anchored conservation skill when mapping residues; it does not independently establish a function.

## Supported example decisions

A local sequence fragment can be a useful alignment without being a complete Pfam domain or full-protein functional match. Report query/target intervals, coverage and model/domain boundaries. A future profile result needs its own interval assessment; fragment length alone cannot establish a domain call.
2. Explanatory coordinate arithmetic only: protein length 1000, ali 101..200, envelope 95..205 and model 1..100 of 100 yield protein alignment-span fraction 100/1000 and model-span fraction 100/100. This can be a complete local domain model match within a longer architecture; the different denominators are not contradictory. These invented numbers illustrate representation, not native detection performance.
3. If a protein ends halfway through a supported model interval, report a partial domain candidate and construct/assembly uncertainty. A family-level partial finding remains reportable even when exact activity is unresolved.

## InterPro intake caveat

The acquired InterProScan v5 output documentation warns that 5.78-109.0 is the final v5 release. Its TSV reports only sequences with matches, has member-method-specific score semantics, optional GO/pathway columns and `-` for missing annotations. Keep protein input IDs for the denominator; a missing row does not establish a biological negative. GO mappings remain computational annotation evidence, not a new experiment. The v5 schema is not assumed for v6 or a different producer.

[Query-anchored conservation](../skills/sequence-bioinformatics/alignments/query-anchored-conservation/SKILL.md) is used only when residue alignment/coordinate interpretation is needed.
