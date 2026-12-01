---
name: ligand-physicochemical-descriptors
description: "Calculate auditable ligand formula, mass, polarity and hydrogen-bond descriptors while preserving chemical identity, isotope state and explicit salt-parent decisions."
---

# Audit ligand physicochemical descriptors

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Pin the molecular record, sanitization, stereochemistry, isotopes, charge and protonation state. Retain the source structure alongside any normalized representation. For a salt or mixture, state which fragment and chemical state the requested descriptors describe.
2. Record the toolkit and descriptor definitions. For RDKit, also retain the rotatable-bond strictness option and whether TPSA includes sulfur and phosphorus; these choices can change the reported descriptor without a change of compound. Distinguish monoisotopic exact mass from average molecular weight, calculated logP from pH-dependent logD and a charge-state m/z from the neutral molecule's mass.
3. Calculate formula, formal charge, mass, topological polar surface area, hydrogen-bond donor and acceptor counts, rotatable bonds and any selected model descriptors. Check atom-order invariance and compare formula or exact mass against independent atom totals for a small representative control.
4. Report model values with the chemical state that produced them. A property filter can flag a compound for a stated use, while measured solubility, permeability, aggregation and affinity require their own evidence.

## Execution and evidence

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-physicochemical-descriptors.md)
