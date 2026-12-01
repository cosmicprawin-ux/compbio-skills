---
name: poet2-model-basics
description: "Use PoET-2 with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use PoET-2 with its checkpoint contract

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Retrieval-augmented hierarchical encoder with causal and masked decoders and optional structure conditioning. The paper describes family-centric sequence modeling and optional structural inputs. Preserve its released data and prompt construction details with the exact checkpoint. [Primary documentation](https://github.com/OpenProteinAI/PoET-2).

1. Pin checkpoint, decoder mode and prompt ensemble.
2. Keep homolog structure retrieval and missing-structure policies explicit.
3. Verify whether scores are raw log-likelihoods or WT-relative ratios and preserve variant output order. For indels also record any length adjustment: the paper uses `log_likelihood + alpha * sequence_length` with alpha=1.96 in its comparisons, then subtracts the correspondingly adjusted WT value for a ratio. This differs from averaging per residue; the coefficient is empirical and was not optimal on every benchmark.

## Model details

Read [the checkpoint reference](../../../../references/guide-639ca5a6b0a5e3c5.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Official source, current paper and interface documentation were collected; native runtime validation is pending. The upstream environment uses a customized FlashAttention component. It requires an isolated compatible runtime.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/poet2-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

Bind PoET-2 decoder mode and family-context prompt ensemble to stable target/homolog IDs and optional WT/homolog structures. Record absent-structure policy and indel/substitution position/output order. Conditional embeddings, likelihood ratios, inverse-folding queries and controllable proposals are separate outputs; select the requested supported mode. Return raw log-likelihood versus WT-relative definition and all retrieval/structure conditioning. A customized FlashAttention source dependency is a runtime compatibility requirement, not evidence that the runtime has executed.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/poet2-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

The documented PoET-2 score script can automatically fetch homolog structures from AlphaFold DB using MSA-header accessions. Treat those fetched structures as additional conditioned inputs: resolve and pin accession, sequence, structure revision/hash and missing-structure policy before comparison. For an offline or already fixed cohort, require its permitted local structure cache and explicit missing-input report; do not let a live lookup silently change the prompt ensemble or candidate information. [Official workflow](https://github.com/OpenProteinAI/PoET-2#structure-downloading-and-msa-header-format).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/poet2-model-basics.md)
