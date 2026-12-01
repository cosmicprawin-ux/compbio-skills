---
name: proteinbert-model-basics
description: "Use ProteinBERT with its documented architecture, training data, checkpoint variants and input/output conventions."
---

# Use ProteinBERT with its checkpoint contract

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Architecture combining local sequence processing and global attention, with sequence denoising and function annotation prediction. The original paper reports about 106M UniRef90 proteins and 8,943 common Gene Ontology labels, with annotation availability varying by protein. [Primary documentation](https://github.com/nadavbra/protein_bert).

1. Use the original ProteinBERT loader and global/local input schema.
2. Record how GO labels are supplied or masked in downstream evaluation.
3. Prevent target-derived annotations from becoming prediction inputs in an unintended way.

## Model details

Read [the checkpoint reference](../../../../references/guide-2f215ba49290b1f7.md) for sizes, inputs, applications and evidence scope. Use the [general guide](../../../../references/guide-57e12f75ff7309b6.md) when choosing among objective or architecture families.

Original public repository and paper were archived; model execution is pending. The global annotation channel can carry information unavailable at deployment or during a properly masked benchmark.

## Additional decision checks

- For model-family native coverage, read [public source metadata](../../../../citations/by-skill/proteinbert-model-basics.md). For each model family distinguish source-backed architecture/data descriptions, tokenizer-only checks and native tested modes.

These checks preserve the original native/evidence scope.

## Practical contract and result

Use the original ProteinBERT loader, sequence-local channel and model-specific global annotation dimensions resolved from its config. Record GO annotation availability and whether annotations are supplied or masked for each downstream role. The source describes about 106M UniRef90 proteins and 8,943 common GO labels, with uneven annotation availability. Return the sequence/global input contract and requested residue/protein representation or supervised output, documenting that target-derived annotations were not accidentally provided as prediction inputs.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/proteinbert-model-basics.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/proteinbert-model-basics.md)
