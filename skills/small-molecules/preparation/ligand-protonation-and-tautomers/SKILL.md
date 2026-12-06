---
name: ligand-protonation-and-tautomers
description: "Enumerate and audit small-molecule solution protonation candidates and tautomers with explicit pH, charge, stereochemistry and source-state provenance."
---

# Audit Ligand Protonation and Tautomers

Enumerate solution ionization states and tautomers separately with explicit pH bounds, charge/stereochemistry verification, and transparent candidate caps.

## Decision Procedure & Commands

1. **Preserve submitted structure & declare chemical context:** Record canonical/isomeric SMILES, formal charge, all defined stereocenters (`@`/`@@`, `E`/`Z`), target `pH` or `pH` window (e.g., `7.4 ± 0.5`), and whether the ligand is free in solution or bound near metals/cofactors.
2. **Enumerate pH-dependent ionization candidates first** (e.g., Dimorphite-DL or `pKa`-based tool) and log exact `pH` range, `pKa` uncertainty tolerance, and candidate cap. Verify heavy-atom connectivity and stereochemistry on every output.
3. **Enumerate tautomers separately with RDKit** and record completion status (a capped enumeration is NOT exhaustive) plus stereochemistry-preservation settings:

```python
from rdkit import Chem
from rdkit.Chem.MolStandardize import rdMolStandardize

mol = Chem.MolFromSmiles("CC(=O)CC(=O)O")  # preserve input isomeric SMILES
params = rdMolStandardize.CleanupParameters()
params.maxTautomers = 100
params.maxTransforms = 1000
params.tautomerRemoveSp3Stereo = False     # avoid silently erasing chiral centers!
params.tautomerRemoveBondStereo = False
enum = rdMolStandardize.TautomerEnumerator(params)
res = enum.Enumerate(mol)
print("completed:", res.status == rdMolStandardize.TautomerEnumeratorStatus.Completed, "n:", len(res))
tautomers = [Chem.MolToSmiles(m, isomericSmiles=True) for m in res]
```

4. **Treat coupled/polyprotic/metal-bound ligands cautiously:** Solution-phase polyphosphate candidates (e.g., ATP `−3`/`−4` at pH `6.5–8.0`) do not determine `Mg²⁺`-bound speciation. Never assign equal probabilities or automatically pick the most highly charged form.

## Sanity Ranges & Worked Checks

| Check | Expected / Recommended Setting | Pitfall |
| --- | --- | --- |
| Target physiological pH | `7.4` (often enumerate `7.4 ± 1.0` to catch borderline `pKa`s) | Point `pH 7.4` misses ionizable groups with `pKa 6.5–8.5` |
| RDKit `res.status` | `Completed` (check explicitly!) | `MaxTautomersReached` / `Canceled` silently truncates candidates |
| Stereochemistry flags | `tautomerRemoveSp3Stereo = False`, `tautomerRemoveBondStereo = False` | Defaults can strip chirality at non-tautomerizing or adjacent sites |
| Connectivity & formula check | Heavy-atom graph conserved across protonation; formula conserved across tautomers | Broken valence or dropped counterion alters identity |
| Canonical tautomer | Deterministic standardization label only | NOT necessarily the lowest-energy solution or bound tautomer |

## Stop / Reject Conditions

- **Reject** silently using `rdMolStandardize.TautomerEnumerator().Canonicalize(mol)` as proof of the biologically dominant or protein-bound tautomer.
- **Reject** any protonation/tautomer output that silently loses defined stereocenters or alters heavy-atom connectivity without explicit flagging.
- **Stop** before fixing a single microstate for polyprotic, metal-chelating, or strongly coupled active-site ligands without pKa/quantum or experimental evidence.

## Acceptance Output

Return input isomeric SMILES/formal charge, tool versions (`Dimorphite-DL`/`RDKit`), `pH` window, completion status and caps, candidate table `(isomeric_smiles, formula, net_charge, stereo_changed)`, and justification for any selected state. See [Dimorphite-DL](https://pmc.ncbi.nlm.nih.gov/articles/PMC6689865/) and [RDKit MolStandardize](https://www.rdkit.org/docs/source/rdkit.Chem.MolStandardize.rdMolStandardize.html).

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-protonation-and-tautomers.md)
