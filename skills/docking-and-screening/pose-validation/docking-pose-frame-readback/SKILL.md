---
name: docking-pose-frame-readback
description: "Read back docking exports, validate ligand identity and report symmetry-aware pose RMSD in a declared receptor frame when a matched reference exists."
---

# Read docking poses in the receptor frame

Bind receptor state/preparation, ligand graph/stereo/protonation, prepared input, seed/rank and output files. Reopen exported poses to check identity, finite coordinates and atom correspondence. Retain attempted poses and failures, including poses that are chemically valid but inaccurate.

Resolve the frame before measuring pose error. Use a common receptor frame or a transform determined independently from receptor correspondences and a declared fitting region. For the inherited helper, transform candidate row vectors into the reference frame as candidate @ rotation + translation; record the direction and units. Use a proper rigid rotation.

A ligand-only fit would erase the displacement this metric measures.

Provide chemically approved bijective atom maps, including allowed symmetry equivalents with stereo respected, and report the minimum RMSD over those maps. Numeric permutation validity does not establish chemical equivalence. A separately chosen implementation does not derive the receptor alignment or approve the molecular graph.

When a matched reference or frame relation is absent, complete supported chemistry/export/plausibility readback and mark reference pose RMSD unavailable. A failed or unknown RMSD comparison does not imply inference failed; successful inference does not imply an accurate pose or binding.

Return pose identities/ranks, accepted/rejected readback, atom selection/mapping, receptor-frame relation/fit region, units and evidence gaps. Keep model confidence (including filename rounding), pose plausibility, reference accuracy and affinity separate. Preserve the requested native rank alongside any explicitly labeled reference-based retrospective analysis.

Apply the coordinate-frame and approved-atom-map checks in the linked receptor-frame note to the actual supplied poses. Keep source preparation, inference, container/runtime state and scientific pose accuracy separate; no baseline archive, helper or earlier timing result is a prerequisite for this review.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/docking-pose-frame-readback.md)
