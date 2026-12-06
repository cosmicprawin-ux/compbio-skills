---
name: ligandmpnn-sequence-design
description: "Design protein sequences with explicit LigandMPNN model selection, ligand context, fixed residues and output-sequence mapping."
---

# LigandMPNN Sequence Design

Run ligand- and ion-aware inverse folding with explicit `model_type=ligand_mpnn`, verified PDB chain/insertion-code selectors, and separate side-chain packing and refolding validation.

## Decision Procedure & Commands

1. **Validate backbone & chemical context:** Confirm all backbone heavy atoms (`N, CA, C, O`) and retained ligand/ion/cofactor `HETATM` records are present and chemically valid. Note that LigandMPNN residue selectors use **deposited chain + residue number + insertion code** (e.g., `B82A`), unlike legacy ProteinMPNN's parsed-chain offset convention.
2. **Set `model_type="ligand_mpnn"` explicitly:** The upstream CLI defaults to `protein_mpnn`, which silently ignores ligand atoms if omitted. Distinguish `chains_to_design` (keeps unselected chains as fixed structural context) from `parse_these_chains_only` (drops unselected chains entirely).
3. **Run pinned LigandMPNN inference and verify outputs:**

```bash
python run.py \
  --model_type "ligand_mpnn" \
  --checkpoint_ligand_mpnn "./model_params/ligandmpnn_v_32_010_25.pt" \
  --pdb_path "complex.pdb" \
  --out_folder "out_lmpnn" \
  --chains_to_design "A" \
  --fixed_residues "A45 A48 B82A" \
  --ligand_mpnn_use_atom_context 1 \
  --temperature 0.1 \
  --batch_size 8 --number_of_batches 2 --seed 42
```

4. **Audit FASTA, stats, and optional packing separately:** Check designed sequence lengths, verify every fixed residue matches the input identity verbatim, and treat `--pack_side_chains 1` as a separate modeling step whose geometry/clashes require independent validation (refolding + ligand-complex scoring).

## Sanity Ranges & Worked Checks

| Flag / Metric | Expected Contract / Range | Pitfall if Misconfigured |
| --- | --- | --- |
| `--model_type` | `"ligand_mpnn"` for ligand/ion conditioning | Default is `"protein_mpnn"` -> silently ignores ligand context |
| `--ligand_mpnn_use_atom_context` | `1` (enabled) | Setting `0` ablates ligand conditioning completely |
| `--ligand_mpnn_cutoff_for_score` | Controls **reported** near-ligand confidence (`Å`, e.g., `8.0`) | Does NOT filter which ligand atoms enter the model |
| `--chains_to_design` vs `--parse_these_chains_only` | `chains_to_design` keeps partner chains as context | `parse_these_chains_only` deletes unselected chains/interfaces |
| `--temperature` | `0.1` (conservative/high recovery) to `0.2–0.3` (diverse) | High `T > 0.5` degrades foldability rapidly |
| Sequence recovery / NLL | Relative sequence-design diagnostics | NOT calibrated binding affinity (`ΔG`) or thermostability (`ΔΔG`) |

## Stop / Reject Conditions

- **Reject** claiming ligand-conditioned design if `--model_type` was left at default (`protein_mpnn`) or `--ligand_mpnn_use_atom_context 0` was passed.
- **Reject** outputs where fixed active-site/motif residues mutated due to wrong chain/insertion-code syntax or chain-dropping via `--parse_these_chains_only`.
- **Stop** before equating high MPNN sequence likelihood or native recovery with binding affinity or functional activity; require independent refolding and biophysical evaluation.

## Acceptance Output

Return exact `model_type`, pinned checkpoint hash/noise level, `chains_to_design`, `fixed_residues` verification pass/fail, `temperature`, `seed`, FASTA/stats/backbone paths, and explicit packing/refolding separation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligandmpnn-sequence-design.md)
