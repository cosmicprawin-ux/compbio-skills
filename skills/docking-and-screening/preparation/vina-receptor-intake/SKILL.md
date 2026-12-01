---
name: vina-receptor-intake
description: "Review an archived receptor and reference ligand, with chain, alternate-location, water, ion and cofactor decisions recorded for Vina preparation."
---

# Review a Vina receptor input

1. Bind the target structure, source model or assembly and author/label chain. Record alternate locations, missing atoms and unresolved residues relevant to the requested site. Identify the reference ligand independently.
2. Create an explicit keep-or-remove decision for waters, ions, cofactors and bound components. Keep experimentally relevant coordination context attached to the reference receipt even when a copy is prepared for a different purpose.
3. Specify the desired receptor export and template compatibility before choosing a preparation tool. Preserve source and prepared artifact identities and validate the coordinates and formats if an export is produced.

## Applicable decision details

Freeze target, receptor state/site and ligand preparation in each comparison arm. Redocking into holo and cross-docking into apo/another conformation are different tasks. Verify which water/metal/cofactor/covalent components the preparation/scoring model represents; preserving one metal coordinate does not preserve its full donor/coordination environment or validate energetics/affinity.

## Release-sensitive decision checks

When changing Meeko versions, pin receptor templates and charge/preparation configuration together with the receptor component decisions. Meeko 0.8.0 release notes include JSON receptor input, residue/template and charge handling changes; these are not evidence that previously unsupported metal/cofactor scoring is now validated. Preserve the full original coordination context, old derived input and source-to-prepared atom map before testing a new export.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/vina-receptor-intake.md)
