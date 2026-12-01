---
name: conditional-protein-generation-audit
description: "Specify and audit protein-generation conditions, residue mappings and evaluation counts, keeping constraint satisfaction, refolding consistency and experimental function separate."
---

# Conditional protein generation audit

Apply to an established generation task or its evaluation. Preserve the chosen task and model; unrelated published metrics do not rank checkpoints for this request.

Bind each condition to its implementation: fixed sequence, fixed coordinates, allowed lengths/flexible context, motif, ligand/target, symmetry or semantic function. Record whether it is hard masking, learned conditioning, guidance, rejection filtering or fine-tuning, and whether the chosen checkpoint supports it. Preserve chain, residue/insertion-code and atom mappings through generation; include ligand graph/stereo/protonation, metals, covalent links and target crop when relevant.

Judge the condition actually requested. Hard coordinate preservation is an invariant in a shared declared frame. A soft motif condition instead needs its declared atom selection, alignment and tolerance; applying the exact-fixed-coordinate helper to it would reject legitimate approximate conditioning. Do not use an unrestricted fit to hide relative motif/target displacement. If changing frame, transform the reference and conditioned structure consistently.

Evaluate generated geometry separately from independently refolded geometry. Report constraint/chemical validity, refolding consistency, sequence diversity, structural clusters and training-neighbor novelty as distinct results. Fix task-specific thresholds and selection rules before inspecting held-out results. A 2D sequence-embedding plot is not evidence of structural diversity.

Keep attempted backbones, sequences per backbone, successful outputs, rejects and missing results in the denominators. Record generator/designer/refolder versions, seeds, recycles, selection budget, MSA/templates/PLM context and applicable overlap controls. Interpret length/flexible-region effects; removing evolutionary context can also cause false negatives and is not a universal repair.

Return the constraint manifest/mappings, counts and metric definitions, plus a bounded conclusion: satisfied generated condition; refolding consistency; measured expression/folding/stability; measured activity/affinity. Classifier guidance, low RMSD or confidence alone cannot promote one level to another.

Read [conditioning details](../../../../references/guide-b98788a89c35f5f3.md) for native protocol differences and [bounded source notes](../../../../references/guide-1d4cfed808051d2d.md) for refolding/diversity evidence. The inherited Ca/token helper is a finite canonical-token/shared-frame contract, not a generator or universal validator for noncanonical residues. [Public source metadata](../../../../citations/by-skill/conditional-protein-generation-audit.md) records the source scope. Select an executable checker separately for the actual model and condition.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/conditional-protein-generation-audit.md)
