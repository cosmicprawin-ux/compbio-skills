---
name: single-cell-doublets-ambient-rna
description: "Choose and review capture-aware doublet and ambient-RNA handling with suitable inputs, preserved scores and explicit correction assumptions."
---

# Single cell doublets ambient rna

Resolve realistic capture partitions before doublet calling; donors mixed in one capture are not automatically separate collision spaces. Select a method matched to the assay and available inputs. Record model/version, expected-rate assumptions, threshold, seed and scores/calls. Honor an explicitly selected method rather than silently substituting another.

A doublet score or simulation-derived call is model output, not a known label. Retain calls for review and examine high-RNA real populations, homotypic limitations and capture loading context. Neither a fixed demonstration threshold nor a small percentage of calls establishes accuracy. Changing the expected doublet rate changes assumptions; compare justified settings before irreversible exclusion.

For ambient RNA, check method-specific background and count requirements. SoupX's documented channel setup uses droplets/counts and clustering; filtered counts alone cannot recreate the missing empty-droplet evidence. Preserve the original counts, estimated contamination, corrected values, resource version and downstream sensitivity as distinct artifacts. Do not invent raw background, contamination fractions or correction success.

When inputs are insufficient, produce a bounded QC review and an explicit unmet-input record. Documentation of SoupX/CellBender/scDblFinder does not make their pipelines natively tested. Follow the intake skill for capture/feature/count identity and keep downstream effect claims conditional.

Read [public source metadata](../../../../citations/by-skill/single-cell-doublets-ambient-rna.md) before interpreting the worked example. Use the task-specific scientific checks; obtain runtime/site details from the separate execution profile.

Return model assumptions, scores/calls and accepted or unmet correction inputs while preserving original counts. The 43 Scrublet calls in the retained filtered PBMC example have no known truth labels; neither those calls nor documentation of another method qualify ambient removal or doublet accuracy.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/single-cell-doublets-ambient-rna.md)
