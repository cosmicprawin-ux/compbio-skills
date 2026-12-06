---
name: pdb-mmcif-curation
description: "Inspect and selectively export local PDB or mmCIF coordinates when chain namespaces, residue identifiers, alternate locations, or retained ligands and cofactors matter."
---

# Curate PDB and mmCIF Coordinates

Inspect deposited models, chain/entity namespaces, alternate locations, and ligands/cofactors before exporting a verified coordinate subset without silent identifier loss.

## Decision Procedure & Commands

1. **Preserve source digest & inspect full structure hierarchy before filtering:** Never assume observed coordinate count equals deposited sequence length (missing loops/residues remain unknown). In mmCIF, distinguish **`auth_asym_id`** (author chain) from **`label_asym_id`** (mmCIF entity chain); in legacy PDB, check `segid` if chain letters repeat.
2. **Handle extended PDB/CCD identifiers cleanly (through 2026-11-29):** Accept extended PDB IDs (`pdb_` + 8 alphanumeric chars) without trimming prefixes/leading zeros, and accept **5-character CCD ligand codes** (3-character legacy PDB residue fields truncate new CCD codes—prefer mmCIF whenever identifiers or >99,999 atoms exceed PDB format limits).
3. **Inspect namespaces, alternate locations, and non-polymers cleanly with Gemmi (or Biopython):**

```python
import gemmi

st = gemmi.read_structure("entry.cif")
print("models:", len(st), "chains:", [(c.name, len(c)) for c in st[0]])
for ch in st[0]:
    alts = {a.altloc for r in ch for a in r if a.altloc != "\x00"}
    ligs = [(r.name, str(r.seqid), r.subchain) for r in ch.get_ligands()]
    if alts or ligs:
        print(f"chain {ch.name}: altlocs={sorted(alts)}, ligands={ligs}")
# Export only mutually compatible conformers (never merge exclusive altLoc A + B into one site):
st.remove_alternative_conformations()  # retains highest-occupancy / primary conformer explicitly
st.make_mmcif_document().write_file("curated_subset.cif")
```

4. **Verify exported readback:** Reopen the newly written file and confirm atom counts, retained polymer/ligand/ion instances, insertion codes, unit cell, and unchanged source SHA-256 digest.

## Sanity Ranges & Worked Checks

| Check / Constraint | Expected Contract | Failure / Lossy Trap |
| --- | --- | --- |
| PDB format limits | `<= 99,999` atoms, `1`-char chain ID, `3`-char residue/CCD name | Extended 5-char CCD IDs or large complexes require **mmCIF** |
| Chain namespace (`mmCIF`) | Explicitly state `auth_asym_id` vs `label_asym_id` | Ligands often share `auth_asym_id` with protein but get distinct `label_asym_id` |
| Alternate locations (`altLoc`) | Select ONE mutually compatible conformer (sum occupancy `<= 1.0`) | Merging `altLoc A` and `B` creates impossible `~0.5 Å` steric clashes |
| Polymeric peptides | Polymer chain (`_entity.type = polymer`), NOT non-polymer ligand | Filtering by `HETATM` misses peptide ligands |
| Subset export scope | Retains selected coordinates only | Drops biological assembly/deposition metadata; keep original file |

## Stop / Reject Conditions

- **Reject** silently picking one chain, model, or ligand instance when multiple copies match an ambiguous query (return candidate `(model, auth_chain, label_chain, seqid, comp_id)` tuples and ask).
- **Reject** exporting 5-character CCD IDs or >99,999-atom assemblies to legacy PDB without an explicit, reversible lossy-mapping table.
- **Stop** if a curated coordinate subset is claimed to represent the complete biological assembly without verifying `_pdbx_struct_assembly_gen` symmetry operators.

## Acceptance Output

Return unchanged source digest, format (`mmCIF` vs `PDB`), resolved `(model, auth_asym_id, label_asym_id)` and residue/insertion-code map, altLoc policy, explicit retained/removed ligand/ion/water inventory, and readback verification of the new output file. See [wwPDB mmCIF FAQ](https://mmcif.rcsb.org/docs/faqs/pdbx-mmcif-faq-general.html) and [RCSB identifiers](https://www.rcsb.org/docs/general-help/identifiers-in-pdb).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pdb-mmcif-curation.md)
