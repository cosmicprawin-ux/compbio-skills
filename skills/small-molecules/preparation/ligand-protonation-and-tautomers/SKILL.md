---
name: ligand-protonation-and-tautomers
description: "Enumerate and audit small-molecule solution protonation candidates and tautomers with explicit pH, charge, stereochemistry and source-state provenance."
---

# Audit ligand protonation and tautomers

1. Keep the submitted or deposited structure and define the intended setting, including pH or pH range, cofactor and metal context, and whether the ligand is free or bound. Record original formal charge and all assigned stereochemistry.
2. Enumerate pH-dependent ionization candidates using a versioned tool and record its pH, uncertainty and candidate cap. List each candidate with its exact isomeric graph and net charge. Verify the underlying heavy-atom connectivity and supported stereochemistry, and flag any changed atom assignments.
3. Enumerate tautomers as a separate operation. Record the parent state, formula, charge, changes in bond order and hydrogen placement, and whether enumeration completed. A canonical tautomer is a consistent representation. For RDKit enumeration, retain completion status, tautomer/transform limits and the settings that remove or reassign stereochemistry at transformed sites; a capped or cancelled result is not exhaustive. Assign a dominant or bound state only with supporting evidence.
4. Treat strongly coupled sites, polyprotic ligands and metal-binding systems as interpretation cases.

[Dimorphite-DL method](https://pmc.ncbi.nlm.nih.gov/articles/PMC6689865/), [RDKit tautomer API](https://www.rdkit.org/docs/source/rdkit.Chem.MolStandardize.rdMolStandardize.html)

## Applicable decision details

Report enumerated candidates as candidates, without assigning equal probabilities or selecting the most highly charged form automatically. The archived solution ATP −3/−4 candidates at pH 6.5–8.0 do not decide Mg-bound ATP speciation or populations. Retain the selected state's exact isomeric graph and charge together with metal/cofactor context; a canonical tautomer supplies a representation choice, not a dominant or bound state.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ligand-protonation-and-tautomers.md)
