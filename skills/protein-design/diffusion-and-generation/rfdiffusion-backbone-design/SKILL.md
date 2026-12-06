---
name: rfdiffusion-backbone-design
description: "Prepare RFdiffusion backbone design with validated contigs, motif/target maps and separate sequence-design and refolding handoffs."
---

# RFdiffusion Backbone Design and Motif Mapping

Configure RFdiffusion backbone generation with verified author-residue contig mappings, isolated outputs, and auditable `.trb` handoffs to sequence design and refolding.

## Decision Procedure & Commands

1. **Select task mode and pin checkpoint/release explicitly:** Choose unconditional generation, motif scaffolding, binder design, or partial diffusion with its matching checkpoint. Note: RFdiffusion3 (RosettaCommons Foundry) uses a distinct model registry, schema, and conditioning—never treat RFD3 as a drop-in swap for RFdiffusion 1/2 Hydra flags, and always pin exact checkpoint hashes rather than a moving `latest` alias.
2. **Audit PDB author numbering before writing contigs:** RFdiffusion contigs reference PDB **chain + author residue numbers** (e.g., `A10-25`), whereas `provide_seq` uses **zero-based indices**—never mix coordinate systems. Always quote Hydra list arguments in shell commands.
3. **Run backbone generation into an isolated prefix and read `.trb` mapping:**

```bash
# Quote Hydra contigmap list as a single shell argument; write to an isolated prefix:
python scripts/run_inference.py \
  inference.output_prefix=out_rfd/design \
  inference.input_pdb=target_motif.pdb \
  'contigmap.contigs=[10-20/A10-25/15-25]' \
  inference.num_designs=10 \
  inference.deterministic=True
```

```python
import pickle
trb = pickle.load(open("out_rfd/design_0.trb", "rb"))
# Verify exact input author-residue -> generated output-residue correspondence:
print("con_ref_pdb_idx -> con_hal_pdb_idx:", list(zip(trb["con_ref_pdb_idx"], trb["con_hal_pdb_idx"]))[:5])
print("inpaint_seq_mask sum (fixed):", int(trb["inpaint_seq"].sum()))
```

4. **Hand off cleanly to sequence design & independent refolding:** RFdiffusion outputs poly-glycine backbones at diffused positions. Preserve immutable design IDs through backbone -> sequence design (ProteinMPNN/LigandMPNN) -> refolding (AF2/ESMFold/AF3) and motif RMSD checks. Keep denoising and post-hoc report generation as separate steps so reporting failures can be fixed on CPU without repeating denoising.

## Sanity Ranges & Worked Checks

| Artifact / Field | Expected Meaning / Target | Common Pitfall |
| --- | --- | --- |
| Output PDB B-factor column | Fixed (`1.0`) vs diffused (`0.0`) flag | **NOT pLDDT!** Read native denoising stats from `.trb` |
| Contig coordinate system | PDB chain + author residue ID (`A10-25`) | `provide_seq` is 0-based; off-by-one shifts corrupt motifs |
| Diffused residue identities | Glycine (`GLY`) placeholders in output PDB | Must run sequence design before structure/function claims |
| Motif backbone RMSD (post-refold) | Typically `< 1.0–1.5 Å` (task-dependent) | Backbone generation alone does NOT prove designability |
| Self-consistency `scRMSD` (post-refold) | Commonly `< 2.0 Å` over designed scaffold | Must verify with independent sequence design + structure predictor |

## Stop / Reject Conditions

- **Reject** interpreting output PDB B-factors as pLDDT confidence scores.
- **Reject** passing backbones directly to functional claims without `.trb` motif-map verification, sequence design, and independent refolding checks.
- **Stop** if `con_ref_pdb_idx` in `.trb` does not match the intended input author residues or if chain breaks (`0`) are misplaced in multi-chain binder contigs.

## Acceptance Output

Return pinned checkpoint/release, resolved Hydra config, isolated PDB + `.trb` digests, verified `con_ref_pdb_idx -> con_hal_pdb_idx` fixed-motif map, and explicit downstream sequence-design/refolding handoff contract.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/rfdiffusion-backbone-design.md)
