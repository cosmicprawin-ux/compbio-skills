---
name: bulk-rnaseq-design-replication
description: "Plan bulk RNA-seq experimental units, replication, pairing and directional contrasts before count-model analysis."
---

# Plan bulk RNA-seq units, replication and contrasts

State the biological question, organism/tissue, comparison and target estimand before choosing chemistry, depth or sample counts. Record poly(A) versus ribosomal-depletion protocol, strandedness, input quality and processing differences rather than treating all RNA-seq as interchangeable.

Define the independent experimental unit (for example donor, animal or independently prepared biological culture) and map unit to sample, library, sequencing run and read partition. Multiple files/lanes/runs do not add biological replication. Combine verified partitions of one library only once under compatible reference/feature/counting policies and preserve membership.

Separate library preparations from one sample require a protocol-aware aggregation/model decision; never sum biological replicates as sequencing partitions.

Justify replication using expected variability, effect sizes, design and the intended inference. Published high-replication benchmarks provide context, not a universal minimum or proof of power for a new tissue/organism. Balance conditions across batches and preserve randomization/blocking metadata. Report units surviving exclusions rather than the headline number of files.

For paired/repeated designs, require an explicit donor/unit mapping. Filenames, title suffixes and run accessions cannot establish pairing. A verified simple paired design may include subject and condition; more complex dependence needs a suitable repeated-measures method. Mark unknown pairing unresolved instead of inventing subjects.

Write the contrast in words and coefficients, including numerator, denominator and direction. Under treatment coding with condition A as baseline, B-minus-A selects the B coefficient; other parametrizations require their actual linear combination. Construct the actual sample-by-coefficient design matrix X under the declared coding, with keyed sample rows, explicit levels and finite numeric covariates.

Compute its numerical rank and aliases with a compatible QR/SVD implementation and report the declared rank tolerance. A contrast c is estimable only when it is orthogonal to every vector in null(X), equivalently in the row space of X. Check the null-space projection/residual under that tolerance; a coefficient name alone does not establish estimability. Rank-deficient designs may retain some estimable contrasts.

Use a compatible fitter; if it requires full column rank, reparameterize only while preserving the same estimable quantity. A nonestimable confounded contrast needs an improved design or additional evidence, not a renamed coefficient. State the implementation/tolerance and unresolved pairing/batch metadata before fitting.

Return the unit/sample/library/run map, replication assumptions, contrast and unresolved metadata.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-design-replication.md)
