---
name: diffdock-ligand-docking
description: "Prepare DiffDock or DiffDock-L protein/ligand docking, preserving stereochemistry, coordinates and the distinction between pose confidence and affinity."
---

# DiffDock ligand pose generation

Protein PDB or an explicitly selected sequence-folding route; a stereochemically defined ligand SDF/MOL2/SMILES; matching checkpoints and inference config.

1. Prepare receptor and ligand identities, protonation/tautomer/stereochemistry and missing structure deliberately; PDBQT is not a universal bond-order-preserving ligand interchange.
2. Select DiffDock versus DiffDock-L and matching score/confidence model configurations. The native ligand reader defaults to unsanitized loading; explicitly validate the chemical graph.
3. Use the CSV schema complex_name, protein_path, ligand_description and protein_sequence where applicable. Keep embeddings and SO(2)/SO(3) caches bound to input and model/configuration identities; preparation/resource staging belongs in execution guidance.
4. Generate ranked SDF poses in a new directory; retain atom mapping and frame, and review clashes/stereochemistry alongside native confidence.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/diffdock-ligand-docking.md) for architecture, release differences, examples and the tested boundary.

Rank-one pose RMSD was 4.3654 Å with confidence −2.96: poor redocking, not an accuracy success. CPU-native embeddings/graphs were frozen and injected only at the dataset-loader boundary. Confidence is not affinity; results do not establish held-out performance.

## Applicable decision details

Retain every generated pose and its native rank/confidence with receptor frame, atom map and chemical state. Compare to a reference using receptor alignment and symmetry-aware ligand correspondence without an independent ligand fit that would erase pose displacement. Report graph/state consistency, intramolecular geometry and receptor/cofactor clashes separately from reference-pose recovery. Preserve the poor 1a0q redocking verdict even though native model calls and SDF export succeeded; neither native confidence nor a plausible geometry is a binding-affinity measurement.

Three public1a0q native score/confidence samples with frozen CPU dataset inputs; rank-one4.3654Å/confidence−2.96 is poor redocking. Not held-out accuracy or affinity.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/diffdock-ligand-docking.md)
