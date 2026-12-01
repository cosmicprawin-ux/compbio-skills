---
name: bulk-rnaseq-expression-evidence
description: "Review public expression evidence and prepare differential-expression outputs for existing gene/pathway skills without conflating cohorts or measurement types."
---

# Database context and pathway handoff
Use this skill after a count/design audit or when retrieving public expression context. It teaches evidence selection and handoff; it does not download bulk compendia or duplicate existing GO/Reactome/pathway skills.

1. Record the database release, retrieval date, study/sample/run/donor identifiers, tissue/cell population, perturbation, species, reference/annotation, processing pipeline and expression representation. Distinguish depositor-processed tables from consistently reprocessed data. “Uniform processing” does not establish biological comparability or remove batch effects.
2. GTEx V8 atlas abstract describes multiple tissues per donor. Count independent donors rather than tissue libraries, and distinguish expression context from eQTL associations. The captured GTEx portal is a JavaScript shell and is not API/endpoint documentation. No individual/genotype/controlled-access data were accessed.
3. recount3 provides study-level and query interfaces with associated metadata. Inspect current annotation and whether the object contains coverage sums or package-transformed counts; do not assume every “count” file equals featureCounts read assignments. Keep the documented transformation and length/read/paired-end conventions with the object. The captured access docs establish retrieval structure only; no recount transformation was run here.
4. ARCHS4 is a reprocessed public-expression resource. Its original paper documents metadata-driven/data-driven access and acknowledges batch effects and QC inconsistencies. Inspect the actual release pipeline and matrix meaning; do not pool compendia as independent replication when they reuse the same GEO/SRA samples. Track overlap by original accessions and donor/sample lineage.
5. For pathway handoff retain the full tested universe, signed statistic/effect, FDR method, species, identifier namespace/release, filtering and contrast. Resolve one-to-many mappings explicitly, report unmapped/colliding IDs and avoid replacing the measured/tested universe with all genes in a genome. An empty discovery set is valid: retain the nonempty tested universe and mapping, report an explicit no-discovery outcome, and skip discovery enrichment. Mapping source/target identities must be canonical scalar strings; reject placeholders and container values. Pass the auditable artifact to existing GO/Reactome/enrichment skills for the chosen test. No pathway enrichment was executed in this procedure.
6. Expression, association, enrichment and coexpression are different evidence types. Transcript abundance is not protein abundance, binding affinity, mechanism, clinical utility or causality. Public headline sample counts are not post-filter independent usable samples.

Read [public source metadata](../../../../citations/by-skill/bulk-rnaseq-expression-evidence.md) before using a database-specific statement.

## Practical result and retained limits

Return a source/sample/donor/representation ledger and a signed effect/statistic plus the full tested universe, identifier mapping/exclusions and contrast. The historical native edgeR example tests 15,186 genes after filtering from 27,179 in six basal libraries; this universe is not all genes or the discovery subset. If no genes pass discovery criteria, report no discovery and skip discovery enrichment while retaining a nonempty tested universe/mapping. GTEx abstracts and portal/Atlas navigation shells do not supply undocumented API or processed-result contracts.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-expression-evidence.md)
