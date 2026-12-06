---
name: alphagenome-regulatory-variant-review
description: "Audit non-coding and regulatory variant effect predictions with Google DeepMind AlphaGenome while enforcing genomic coordinate provenance, tissue context and non-commercial API ToS."
---

# AlphaGenome Regulatory Variant Effect Review

Plan and interpret genomic sequence-to-function predictions (RNA-seq, splicing, chromatin accessibility, histone marks, 3D contact maps) with Google DeepMind AlphaGenome while enforcing exact reference genome coordinates, cell-type specificity, and strict licensing boundaries.

## Decision Procedure & Commands

1. **Enforce licensing and access boundaries before running:** The official `alphagenome` Python client repository is **Apache 2.0**, while the hosted **AlphaGenome API / AlphaGenome Atlas** is free strictly for **non-commercial academic research** under the AlphaGenome Terms of Service: **(a)** outputs must NOT be used to train other ML models, **(b)** predictions are theoretical research only and must NOT be used for clinical diagnosis, and **(c)** commercial/enterprise workloads require Vertex AI / Google Cloud licensing.
2. **Verify genome build (`GRCh38`/`hg38` vs `mm10`), strand, and exact REF/ALT alleles:** Never submit unverified `hg19` coordinates to an `hg38` endpoint. Confirm `ref_genome[chrom:pos]` matches the declared `REF` allele before computing variant deltas (`ALT - REF`).

```python
# Opt-in research usage pattern (requires ALPHAGENOME_API_KEY in private env; never hardcode keys):
import os
from alphagenome.data import genome
from alphagenome.models import dna_client

model = dna_client.create(os.environ["ALPHAGENOME_API_KEY"])
interval = genome.Interval(chromosome="chr17", start=7_661_779, end=7_687_550)  # hg38 example window
variant = genome.Variant(chromosome="chr17", position=7_675_088, reference_bases="C", alternate_bases="T")
# Request ONLY biologically relevant ontology/tissue tracks and output modalities (RNA_SEQ, SPLICE_SITES, ATAC):
outputs = model.predict_variant(
    interval=interval, variant=variant,
    requested_outputs=[dna_client.OutputType.RNA_SEQ, dna_client.OutputType.SPLICE_SITES],
    ontology_terms=["UBERON:0002107"],  # match exact UBERON/CL tissue/cell ontology ID!
)
```

3. **Keep regulatory modalities, cell types, and directionality distinct:** Compare `ALT` vs `REF` tracks within the **matched cell-type/tissue ontology term** and verify whether splicing junction shifts (`donor`/`acceptor` gain/loss), expression fold-change, or chromatin accessibility drive the predicted signal. Pair with experimental eQTL/sQTL, MPRA, or ClinVar evidence before proposing mechanism.

## Sanity Ranges & Worked Checks

| Check / Parameter | Expected Contract | Pitfall / Failure Mode |
| --- | --- | --- |
| Reference genome build | Exact match (`hg38`/`GRCh38` or `mm10`) + verified `REF` base | `hg19` vs `hg38` coordinate shift evaluates the wrong genomic locus silently |
| Window length & centering | Variant centered inside supported context window (up to `1 Mb` in AlphaGenome) | Truncated window misses distal enhancers/CTCF loop boundaries |
| Tissue / cell ontology | Explicit `UBERON:` / `CL:` / `EFO:` ID matched to disease biology | Pooling irrelevant tissues dilutes cell-type-specific regulatory effects |
| Strand & splicing orientation | Check gene strand (`+`/`-`) when interpreting exon skipping or transcript levels | Unchecked strand inverts sense vs antisense transcription |
| Licensing & ToS compliance | Non-commercial research; **no ML distillation/training** from outputs | Training downstream ML models on AlphaGenome outputs violates ToS |

## Stop / Reject Conditions

- **Reject** submitting variants with unverified genome assembly (`hg19` vs `hg38`) or mismatched `REF` base against the reference FASTA.
- **Reject** storing or reusing AlphaGenome API predictions as training labels for another machine-learning model (prohibited by AlphaGenome ToS) or issuing clinical/medical guidance.
- **Stop** before claiming causal disease pathogenicity from a predicted chromatin/expression track delta without matched tissue validation or orthogonal genetic evidence (gnomAD, ClinVar, eQTL/MPRA).

## Acceptance Output

Return genome assembly (`hg38`/`mm10`), verified `(chrom, pos, REF, ALT)`, window bounds, exact `UBERON`/`CL` ontology terms, per-modality `ALT - REF` summaries, non-commercial ToS acknowledgment, and orthogonal experimental evidence links.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/alphagenome-regulatory-variant-review.md)
