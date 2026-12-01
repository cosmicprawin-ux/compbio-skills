---
name: cyclic-peptide-permeability-evidence
description: "Curate and interpret cyclic-peptide membrane-permeability evidence from CycPeptMPDB and original assays while preserving chemical identity, endpoint, censoring, conditions and source lineage."
---

# Cyclic peptide permeability evidence

Use for cyclic-peptide permeability curation, feature/label preparation, or interpreting a CycPeptMPDB measurement. This skill evaluates evidence meaning; it does not predict activity, authorize database extraction, or establish that a project has enough independent samples.

## Read the source correctly

Read [public source metadata](../../../../citations/by-skill/cyclic-peptide-permeability-evidence.md) C01–C09 and the [public source metadata](../../../../citations/by-skill/cyclic-peptide-permeability-evidence.md). The archived primary paper is a 2023 snapshot, not a verified current database release. The official live site was unavailable during collection; do not claim a current schema from this archive. Historical counts in the paper are neither usable sample counts nor independent observations.

CycPeptMPDB distinguishes measured log-scaled permeability `LogP_exp` from calculated molecular lipophilicity `LogP`/MolLogP. Store these in different fields. When the original relation is unknown, mark it unknown; never silently reinterpret a database floor as an exact observation [C01, C02, C07].

## Preserve a measurement record

Preserve missing conditions as unknown. Do not fill a study's missing pH from another study's protocol.

Retain assay families separately: PAMPA is an artificial-membrane assay; Caco-2, MDCK and RRCK have cell-system-specific conditions. Preserve the source's endpoint spelling, e.g. `Pe` versus `Papp`, before mapping it. A database's selected representative assay or visual high/low category is a curation decision, not evidence of assay equivalence. The paper records multiple assays and describes a representative selection rule [C03, C08, C09]. Prefer the individual measurement for a defined scientific comparison.

Convert a known linear permeability to cm/s only with a declared unit. For example, synthetic `20 nm/s = 2e-6 cm/s`, with `log10(P/(1 cm/s)) = −5.69897`. A source's `2` in units `10^-6 cm/s` is the same magnitude. `log10(P/(1 cm/s)) = −6` means `1e-6 cm/s`; `−log10(P/(1 cm/s)) >= 6` means `P <= 1e-6 cm/s`, reversing the relation. Reject booleans, NaN, infinity, nonpositive linear permeability, and ambiguous numeric strings until explicitly curated. A bound is a bound after conversion, not an exact label.

A Caco-2 directional ratio is `Papp(B-to-A)/Papp(A-to-B)` only for exact positive paired observations of the same compound, source, protocol, conditions and replicate pair. Synthetic `6e-6/2e-6 = 3`. A missing direction, censored value, different pH, or mismatched assay forbids this point ratio. A ratio alone does not identify a transporter or establish an efflux mechanism. Record which directional numerator was used. Empty/whitespace or mistyped identity and provenance, or missing/unknown assay conditions, produce an unknown ratio rather than a paired value. The illustrative guard requires nonblank string identifiers and explicit pH, temperature, duration, membrane and concentration; this conservative local schema must be curated for other source protocols.

## Preserve chemical identity and lineage

Use a stereo-aware molecular graph or a verified HELM representation plus the exact monomer dictionary/version and attachment rules [C04]. Keep cyclization sites, lariat branches, D stereochemistry, N-methylation, other noncanonical monomers and end groups. A natural-amino-acid analog or plain FASTA sequence loses identity. See [nonribosomal representation](../nonribosomal-peptide-representation-evidence/SKILL.md). The 2023 CycPeptMPDB monomer definition and absence of disulfide-containing peptides are scope facts, not a general rule for cyclic peptides [C05].

Retain alternate source/assay measurements even when structures match [C06]. Track the earliest experimental source separately from later databases, reviews and copied values. Split auditing must check chemical identity, scaffold/family, original publication and assay lineage; keep technical replicates and reused measurements grouped. Cross-database accession differences do not establish independent evidence. Unknown lineage or scaffolds leave independence unresolved. Do not report a post-filter independent count from these examples.

## Practical offline check

Validate explicit units, censoring/unknowns, declared ratio pairing and split keys. Treat source-specific chemical parsing and assay-context mapping as separate required evidence; normalized metadata cannot infer missing chemistry, validate an assay or estimate predictive performance.

Report raw and converted measurements together, selected comparisons and exclusions, exact source/claim citations, unresolved conditions and censoring, and the scope of any illustrative checks. All source-specific rights remain in the materials manifest; article licenses do not license underlying database contents.

Choose any executable parser or numerical checker separately and retain its actual version and declared input schema. The unit, censoring, pairing and identity audit can proceed directly on the supplied records.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/cyclic-peptide-permeability-evidence.md)
